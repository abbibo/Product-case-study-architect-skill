#!/usr/bin/env python3
"""Collect, inspect, classify, and deduplicate visual assets in a repository or ZIP.

Uses pure Python 3 standard library only (reads PNG, JPEG, GIF, WebP, SVG headers directly).
Outputs `asset-inventory.json` and `asset-inventory.md`.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import struct
import sys
import zipfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Tuple

IGNORE_DIRS = {
    ".git", "node_modules", ".next", ".nuxt", "dist", "build", "out",
    "__pycache__", ".venv", "venv", "vendor", ".dart_tool", "Pods",
}

ASSET_EXTENSIONS = {
    ".png", ".jpg", ".jpeg", ".webp", ".gif", ".svg", ".ico",
    ".mp4", ".webm", ".mov", ".fig", ".sketch", ".pdf",
}

CODE_TEXT_EXTENSIONS = {".md", ".mdx", ".txt", ".json", ".tsx", ".jsx", ".html", ".ts", ".js"}


def should_ignore(rel: str) -> bool:
    return any(p in IGNORE_DIRS for p in Path(rel).parts)


def parse_image_dimensions(ext: str, data: bytes) -> Tuple[Optional[int], Optional[int]]:
    """Extract (width, height) from common image formats using pure stdlib."""
    try:
        if ext == ".png" and len(data) >= 24 and data[:8] == b"\x89PNG\r\n\x1a\n":
            w, h = struct.unpack(">II", data[16:24])
            return w, h
        if ext == ".gif" and len(data) >= 10 and data[:6] in (b"GIF87a", b"GIF89a"):
            w, h = struct.unpack("<HH", data[6:10])
            return w, h
        if ext in {".jpg", ".jpeg"} and data.startswith(b"\xff\xd8"):
            idx = 2
            while idx + 4 < len(data):
                if data[idx] != 0xFF:
                    idx += 1
                    continue
                marker = data[idx + 1]
                if marker in {0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF}:
                    if idx + 9 <= len(data):
                        h, w = struct.unpack(">HH", data[idx + 5 : idx + 9])
                        return w, h
                if marker in {0xD8, 0xD9} or (0xD0 <= marker <= 0xD7):
                    idx += 2
                else:
                    if idx + 4 > len(data):
                        break
                    seg_len = struct.unpack(">H", data[idx + 2 : idx + 4])[0]
                    if seg_len < 2:
                        break
                    idx += 2 + seg_len
        if ext == ".webp" and len(data) >= 30 and data[:4] == b"RIFF" and data[8:12] == b"WEBP":
            chunk = data[12:16]
            if chunk == b"VP8 " and len(data) >= 30:
                w = struct.unpack("<H", data[26:28])[0] & 0x3FFF
                h = struct.unpack("<H", data[28:30])[0] & 0x3FFF
                return w, h
            if chunk == b"VP8L" and len(data) >= 25:
                bits = struct.unpack("<I", data[21:25])[0]
                return (bits & 0x3FFF) + 1, ((bits >> 14) & 0x3FFF) + 1
            if chunk == b"VP8X" and len(data) >= 30:
                w = int.from_bytes(data[24:27], "little") + 1
                h = int.from_bytes(data[27:30], "little") + 1
                return w, h
        if ext == ".svg":
            text = data[:8192].decode("utf-8", errors="ignore")
            vb = re.search(r'viewBox\s*=\s*["\'][\d.\-]+\s+[\d.\-]+\s+([\d.]+)\s+([\d.]+)["\']', text, re.I)
            if vb:
                return int(float(vb.group(1))), int(float(vb.group(2)))
            wm = re.search(r'\bwidth\s*=\s*["\']([\d.]+)', text, re.I)
            hm = re.search(r'\bheight\s*=\s*["\']([\d.]+)', text, re.I)
            if wm and hm:
                return int(float(wm.group(1))), int(float(hm.group(1)))
    except Exception:
        return None, None
    return None, None


def classify_asset(rel: str, ext: str, w: Optional[int], h: Optional[int]) -> Tuple[str, bool]:
    """Classify asset type and whether it looks like a presentation mockup."""
    low = rel.lower()
    if any(k in low for k in ("mockup", "device-frame", "showcase", "hero-frame")):
        return "mockup", True
    if any(k in low for k in ("diagram", "wireframe", "architecture", "sitemap", "journey", "blueprint")):
        return "diagram", False
    if any(k in low for k in ("component", "ui-kit", "variant", "button", "card-preview")):
        return "component_preview", False
    if any(k in low for k in ("logo", "brand", "wordmark", "favicon", "og-image")):
        return "brand_asset", False
    if any(k in low for k in ("screen", "screenshot", "capture", "flow", "dashboard", "mobile", "checkout")):
        return "product_screen", False
    if any(k in low for k in ("icon", "sprite")) or (ext == ".svg" and w is not None and w <= 64 and h is not None and h <= 64):
        return "icon", False
    if any(k in low for k in ("illustration", "sticker", "avatar", "banner", "hero")):
        return "illustration", False
    if w is not None and h is not None and w >= 320 and h >= 320:
        return "product_screen", False
    return "unknown", False


def iter_files(source: Path) -> Iterable[Tuple[str, bytes]]:
    if source.is_file() and source.suffix.lower() == ".zip":
        with zipfile.ZipFile(source, "r") as zf:
            names = sorted(zf.namelist())
            top_levels = {Path(n).parts[0] for n in names if not n.endswith("/") and Path(n).parts}
            strip_prefix = len(top_levels) == 1
            for name in names:
                if name.endswith("/"):
                    continue
                p = Path(name)
                rel = Path(*p.parts[1:]).as_posix() if strip_prefix and len(p.parts) > 1 else p.as_posix()
                if not rel or should_ignore(rel):
                    continue
                ext = Path(rel).suffix.lower()
                if ext in ASSET_EXTENSIONS or ext in CODE_TEXT_EXTENSIONS:
                    yield rel, zf.read(name)
        return

    for path in sorted(source.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(source).as_posix()
        if should_ignore(rel):
            continue
        ext = path.suffix.lower()
        if ext in ASSET_EXTENSIONS or ext in CODE_TEXT_EXTENSIONS:
            try:
                yield rel, path.read_bytes()
            except OSError:
                continue


def collect_assets(source: Path) -> Dict[str, object]:
    assets: List[Dict[str, object]] = []
    seen_hashes: Dict[str, str] = {}
    duplicates: List[Dict[str, str]] = []
    design_links: set = set()

    for rel, raw in iter_files(source):
        ext = Path(rel).suffix.lower()
        if ext in ASSET_EXTENSIONS:
            digest = hashlib.sha256(raw).hexdigest()[:16]
            if digest in seen_hashes:
                duplicates.append({"path": rel, "duplicate_of": seen_hashes[digest]})
            else:
                seen_hashes[digest] = rel
            w, h = parse_image_dimensions(ext, raw)
            asset_type, is_mockup = classify_asset(rel, ext, w, h)
            assets.append({
                "path": rel,
                "extension": ext,
                "bytes": len(raw),
                "sha256_prefix": digest,
                "width": w,
                "height": h,
                "asset_type": asset_type,
                "is_mockup": is_mockup,
                "represents": f"Inferred from filename `{Path(rel).name}` — verify exact screen in case study",
            })
        elif ext in CODE_TEXT_EXTENSIONS and len(raw) <= 256 * 1024:
            text = raw.decode("utf-8", errors="ignore")
            for url in re.findall(r"https://(?:www\.)?figma\.com/(?:file|design|proto|board)/[^\s\"')>]+", text):
                design_links.add(url)

    type_counts: Dict[str, int] = {}
    for a in assets:
        t = str(a["asset_type"])
        type_counts[t] = type_counts.get(t, 0) + 1

    gaps: List[str] = []
    if type_counts.get("product_screen", 0) == 0:
        gaps.append("No real product screenshots detected — capture live rendered routes or mark visual gap.")
    if type_counts.get("diagram", 0) == 0:
        gaps.append("No IA/flow/wireframe diagrams found — generate Mermaid diagrams grounded in code routes.")
    if type_counts.get("component_preview", 0) == 0:
        gaps.append("No isolated component/token previews found — capture or render token swatches from CSS/tokens.")

    return {
        "schema_version": "1.0.0",
        "collected_at": datetime.now(timezone.utc).isoformat(),
        "source": str(source),
        "total_assets": len(assets),
        "duplicate_count": len(duplicates),
        "type_breakdown": type_counts,
        "external_design_links": sorted(design_links),
        "assets": assets,
        "duplicates": duplicates,
        "recommended_visual_gaps": gaps,
    }


def render_markdown(inv: Dict[str, object]) -> str:
    lines = [
        "# Visual Asset Inventory & Gap Recommendations",
        "",
        f"- **Source**: `{inv['source']}`",
        f"- **Total Assets Found**: `{inv['total_assets']}` (`{inv['duplicate_count']}` duplicates)",
        f"- **External Figma Links**: {', '.join(inv['external_design_links']) or 'None found'}",
        "",
        "## Discovered Assets",
        "",
        "| Path | Type | Dimensions | Mockup? | Notes |",
        "|---|---|---|---|---|",
    ]
    for a in inv["assets"]:
        dims = f"{a['width']}x{a['height']}" if a["width"] and a["height"] else "n/a"
        lines.append(f"| `{a['path']}` | `{a['asset_type']}` | `{dims}` | `{a['is_mockup']}` | {a['represents']} |")
    if not inv["assets"]:
        lines.append("| _No media assets detected_ | - | - | - | Capture real app screens or create Mermaid diagrams |")

    lines.extend(["", "## Visual Gap Recommendations", ""])
    for g in inv["recommended_visual_gaps"]:
        lines.append(f"- {g}")
    if not inv["recommended_visual_gaps"]:
        lines.append("- Baseline screenshot, diagram, and component coverage present. Verify each image maps to an actual route or state.")
    lines.append("")
    return "\n".join(lines)


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Collect and classify product visual assets from a directory or ZIP.")
    parser.add_argument("source", help="Path to repository directory or .zip archive.")
    parser.add_argument("--output-dir", default="project-output/01-discovery", help="Output directory.")
    args = parser.parse_args(argv)

    source = Path(args.source).resolve()
    if not source.exists():
        print(f"Error: source not found: {source}", file=sys.stderr)
        return 1

    out_dir = Path(args.output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    inv = collect_assets(source)
    (out_dir / "asset-inventory.json").write_text(json.dumps(inv, indent=2), encoding="utf-8")
    (out_dir / "asset-inventory.md").write_text(render_markdown(inv), encoding="utf-8")
    print(f"Collected {inv['total_assets']} assets -> {out_dir / 'asset-inventory.json'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
