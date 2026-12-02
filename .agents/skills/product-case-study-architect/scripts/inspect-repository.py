#!/usr/bin/env python3
"""Inspect a local repository directory or ZIP archive for UX/UI & product intelligence.

Produces deterministic discovery artifacts (`discovery-summary.json` and
`repository-audit-raw.md`) using Python 3 standard library only.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import zipfile
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Tuple

IGNORE_DIRS = {
    ".git",
    "node_modules",
    ".next",
    ".nuxt",
    ".svelte-kit",
    "dist",
    "build",
    "out",
    "coverage",
    "__pycache__",
    ".pytest_cache",
    ".venv",
    "venv",
    "vendor",
    ".dart_tool",
    "Pods",
    ".gradle",
    ".idea",
}

TEXT_EXTENSIONS = {
    ".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs", ".vue", ".svelte", ".astro",
    ".html", ".htm", ".css", ".scss", ".sass", ".less", ".json", ".yaml", ".yml",
    ".toml", ".md", ".mdx", ".py", ".go", ".rs", ".dart", ".swift", ".kt", ".kts",
    ".java", ".rb", ".php", ".sql", ".prisma", ".graphql", ".gql", ".xml",
}

STYLE_EXTENSIONS = {".css", ".scss", ".sass", ".less"}
MARKUP_CODE_EXTENSIONS = {".tsx", ".jsx", ".vue", ".svelte", ".astro", ".html", ".htm", ".dart", ".swift", ".kt", ".xml"}
MAX_READ_BYTES = 512 * 1024


def should_ignore(rel_path: str) -> bool:
    parts = Path(rel_path).parts
    return any(p in IGNORE_DIRS for p in parts)


def iter_source_files(source: Path) -> Iterable[Tuple[str, Optional[bytes]]]:
    """Yield (relative_posix_path, text_or_binary_bytes_if_text) from a directory or ZIP."""
    if source.is_file() and source.suffix.lower() == ".zip":
        with zipfile.ZipFile(source, "r") as zf:
            names = sorted(zf.namelist())
            # Strip common single top-level wrapper folder if present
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
                if ext in TEXT_EXTENSIONS or Path(rel).name in {"Dockerfile", "Gemfile", "Podfile"}:
                    info = zf.getinfo(name)
                    if info.file_size <= MAX_READ_BYTES:
                        yield rel, zf.read(name)
                    else:
                        yield rel, None
                else:
                    yield rel, None
        return

    if not source.is_dir():
        raise FileNotFoundError(f"Source path does not exist or is not a directory/ZIP: {source}")

    for path in sorted(source.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(source).as_posix()
        if should_ignore(rel):
            continue
        ext = path.suffix.lower()
        if ext in TEXT_EXTENSIONS or path.name in {"Dockerfile", "Gemfile", "Podfile"}:
            try:
                if path.stat().st_size <= MAX_READ_BYTES:
                    yield rel, path.read_bytes()
                else:
                    yield rel, None
            except OSError:
                yield rel, None
        else:
            yield rel, None


def detect_stacks_and_deps(files: Dict[str, str]) -> Tuple[List[str], List[str], Dict[str, List[str]]]:
    """Identify frameworks, languages, dependencies, and entry points."""
    stacks: List[str] = []
    deps: List[str] = []
    entries: Dict[str, List[str]] = defaultdict(list)
    all_paths = set(files.keys())

    # Package.json analysis
    for p, content in files.items():
        if Path(p).name == "package.json":
            entries["manifests"].append(p)
            try:
                pkg = json.loads(content)
            except json.JSONDecodeError:
                continue
            combined = {}
            combined.update(pkg.get("dependencies", {}) or {})
            combined.update(pkg.get("devDependencies", {}) or {})
            deps.extend(sorted(combined.keys()))
            dep_keys = set(combined.keys())
            if "next" in dep_keys:
                stacks.append("Next.js")
            if "react" in dep_keys:
                stacks.append("React")
            if "react-native" in dep_keys or "expo" in dep_keys:
                stacks.append("React Native / Expo")
            if "vue" in dep_keys:
                stacks.append("Vue")
            if "nuxt" in dep_keys:
                stacks.append("Nuxt")
            if "svelte" in dep_keys or "@sveltejs/kit" in dep_keys:
                stacks.append("Svelte / SvelteKit")
            if "astro" in dep_keys:
                stacks.append("Astro")
            if "@angular/core" in dep_keys:
                stacks.append("Angular")
            if "tailwindcss" in dep_keys:
                stacks.append("Tailwind CSS")
            if "@storybook/react" in dep_keys or any(".stories." in fp for fp in all_paths):
                stacks.append("Storybook")
            if "typescript" in dep_keys or any(fp.endswith((".ts", ".tsx")) for fp in all_paths):
                stacks.append("TypeScript")

    # Mobile & backend manifests
    if "pubspec.yaml" in all_paths or any(fp.endswith(".dart") for fp in all_paths):
        stacks.append("Flutter / Dart")
        if "pubspec.yaml" in files:
            entries["manifests"].append("pubspec.yaml")
    if any(fp.endswith("Package.swift") or fp.endswith(".swift") for fp in all_paths):
        stacks.append("Swift / SwiftUI")
    if any(fp.endswith(("build.gradle", "build.gradle.kts", ".kt")) for fp in all_paths):
        stacks.append("Kotlin / Android")
    if any(fp in all_paths for fp in ("pyproject.toml", "requirements.txt")) or any(fp.endswith(".py") for fp in all_paths):
        stacks.append("Python")
    if "go.mod" in all_paths:
        stacks.append("Go")
    if not stacks and any(fp.endswith((".html", ".htm")) for fp in all_paths):
        stacks.append("Static HTML / CSS")

    for p in sorted(all_paths):
        low = p.lower()
        name = Path(p).name.lower()
        if name in {"index.html", "main.tsx", "main.ts", "main.jsx", "app.tsx", "app.jsx", "app.py", "main.dart", "contentview.swift", "mainactivity.kt"}:
            entries["app_entries"].append(p)
        elif re.search(r"(^|/)src/app/(layout|page)\.(tsx|jsx|ts|js)$", low) or re.search(r"(^|/)app/(layout|page)\.(tsx|jsx|ts|js)$", low):
            entries["app_entries"].append(p)

    return sorted(set(stacks)), sorted(set(deps)), dict(entries)


def discover_routes_and_screens(files: Dict[str, str]) -> List[Dict[str, str]]:
    """Extract screens and routes across web and mobile conventions."""
    screens: List[Dict[str, str]] = []
    seen = set()

    for path, content in sorted(files.items()):
        low = path.lower()
        # Next.js App Router / Pages Router / Expo Router / SvelteKit / Astro / Nuxt
        if re.search(r"(^|/)(src/)?app/.+/page\.(tsx|jsx|ts|js)$", low) or re.match(r"^(src/)?app/page\.(tsx|jsx|ts|js)$", low):
            route = "/" + re.sub(r"^(src/)?app/?|/page\.(tsx|jsx|ts|js)$", "", path)
            route = "/" if route in {"", "/"} else route.replace("//", "/")
            key = (route, path)
            if key not in seen:
                seen.add(key)
                screens.append({"name": Path(path).parent.name or "Home", "route": route, "source": path, "kind": "file_route"})
        elif re.match(r"^(?:src/)?app/(?!api/).+\.(tsx|jsx|ts|js)$", low):
            stem = Path(path).stem
            if stem not in {"_layout", "layout", "loading", "error", "not-found", "+html", "+not-found"} and not stem.startswith("_"):
                rel_route = re.sub(r"^(?:src/)?app/", "", path)
                rel_route = re.sub(r"\.(tsx|jsx|ts|js)$", "", rel_route)
                rel_route = re.sub(r"\([^)]+\)/?", "", rel_route)
                rel_route = re.sub(r"(?:^|/)index$", "", rel_route)
                route = "/" + rel_route.strip("/")
                key = (route, path)
                if key not in seen:
                    seen.add(key)
                    screens.append({"name": stem, "route": route, "source": path, "kind": "app_router_screen"})
        elif re.search(r"(^|/)(src/)?(pages|routes|screens|views)/.+\.(tsx|jsx|vue|svelte|astro|html|dart|swift|kt)$", low):
            name = Path(path).stem
            if name.startswith("_"):
                continue
            route = "/" + re.sub(r"^(src/)?(pages|routes|screens|views)/", "", path)
            route = re.sub(r"\.(tsx|jsx|vue|svelte|astro|html|dart|swift|kt)$", "", route)
            route = re.sub(r"/index$", "", route) or "/"
            key = (route, path)
            if key not in seen:
                seen.add(key)
                screens.append({"name": name, "route": route, "source": path, "kind": "screen_file"})
        elif low.endswith(".html") and "/" not in path:
            route = "/" + ("" if Path(path).stem == "index" else Path(path).name)
            screens.append({"name": Path(path).stem, "route": route, "source": path, "kind": "static_page"})

        # Declarative router matches (<Route path="...">, GoRoute(path: '...'), path: '...')
        for m in re.finditer(r'(?:path\s*[:=]\s*["\'](/[^"\']*)["\']|GoRoute\s*\(\s*path:\s*["\'](/[^"\']*)["\'])', content):
            r = m.group(1) or m.group(2)
            key = (r, path)
            if key not in seen:
                seen.add(key)
                screens.append({"name": r.strip("/") or "root", "route": r, "source": path, "kind": "declared_route"})

    return screens[:200]


def discover_components_and_tokens(files: Dict[str, str]) -> Tuple[List[Dict[str, str]], Dict[str, object]]:
    """Extract UI components and design tokens (CSS vars, hex colors, fonts, token JSON)."""
    components: List[Dict[str, str]] = []
    css_vars: Dict[str, str] = {}
    hex_counter: Counter = Counter()
    fonts: set = set()
    token_files: List[str] = []

    for path, content in sorted(files.items()):
        low = path.lower()
        ext = Path(path).suffix.lower()

        if "components" in low or low.endswith((".stories.tsx", ".stories.ts", ".stories.jsx")):
            if ext in {".tsx", ".jsx", ".vue", ".svelte", ".dart", ".swift", ".kt"}:
                components.append({
                    "name": Path(path).stem.replace(".stories", ""),
                    "source": path,
                    "is_story": ".stories." in low,
                })

        if "token" in Path(path).name.lower() and ext in {".json", ".css", ".scss", ".ts", ".js"}:
            token_files.append(path)

        if ext in STYLE_EXTENSIONS or "tailwind.config" in low or ext in {".html", ".json"}:
            for var_name, var_val in re.findall(r"(--[a-zA-Z0-9_-]+)\s*:\s*([^;}\n]+)", content):
                if len(css_vars) < 120:
                    css_vars[var_name] = var_val.strip()
            for hx in re.findall(r"#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})\b", content):
                hex_counter[hx.lower()] += 1
            for ff in re.findall(r"font-family\s*:\s*([^;}\n\"']+)", content, re.I):
                cleaned = ff.strip().rstrip(",")
                if cleaned and not cleaned.startswith("var("):
                    fonts.add(cleaned)

        # Also catch SwiftUI Color/Font or Flutter ThemeData tokens
        if ext in {".dart", ".swift"}:
            for hx in re.findall(r"0x[fF]{2}([0-9a-fA-F]{6})", content):
                hex_counter[f"#{hx.lower()}"] += 1

    tokens_summary = {
        "token_files": token_files,
        "css_custom_properties": css_vars,
        "top_hex_colors": [{"hex": h, "count": c} for h, c in hex_counter.most_common(25)],
        "font_families": sorted(fonts)[:20],
    }
    return components[:200], tokens_summary


def discover_apis_models_auth(files: Dict[str, str]) -> Dict[str, List[str]]:
    """Detect API routes, fetch calls, data models, and auth/RBAC role signals."""
    apis: set = set()
    models: set = set()
    roles: set = set()
    auth_files: set = set()

    for path, content in sorted(files.items()):
        low = path.lower()
        if "/api/" in low or low.endswith(("routes.py", "router.ts", "endpoints.ts")):
            apis.add(path)
        for m in re.findall(r'(?:fetch|axios\.\w+)\(\s*["`\'](/api/[^"`\'\s]+)', content):
            apis.add(m)
        for m in re.findall(r'@(?:app|router)\.(?:get|post|put|patch|delete)\(\s*["\']([^"\']+)', content):
            apis.add(m)

        if low.endswith(".prisma") or "schema" in low or "models" in low or "types" in low:
            for m in re.findall(r"(?:model|interface|type|class|CREATE TABLE)\s+([A-Z][A-Za-z0-9_]+)", content):
                models.add(m)

        if any(k in low for k in ("auth", "rbac", "permission", "guard", "middleware")):
            auth_files.add(path)
        for m in re.findall(r"(?:role|roles)\s*(?:===|!==|in|:)\s*['\"]([a-zA-Z0-9_-]{2,24})['\"]", content):
            roles.add(m)
        for m in re.findall(r"['\"](admin|owner|member|viewer|editor|moderator|guest|customer|provider|manager|employee|leader)['\"]", content, re.I):
            roles.add(m.lower())

    return {
        "api_signals": sorted(apis)[:50],
        "data_models": sorted(models)[:60],
        "auth_files": sorted(auth_files)[:30],
        "role_signals": sorted(roles)[:30],
    }


def discover_states_and_a11y(files: Dict[str, str]) -> Dict[str, object]:
    """Scan UI/markup code for loading, empty, error states and accessibility markers."""
    state_hits = {"loading": [], "empty": [], "error": []}
    a11y_counts = Counter()
    a11y_risks: List[str] = []

    for path, content in sorted(files.items()):
        ext = Path(path).suffix.lower()
        if ext not in MARKUP_CODE_EXTENSIONS and ext not in STYLE_EXTENSIONS:
            continue

        low_content = content.lower()
        if re.search(r"\b(isloading|loading|skeleton|spinner|aria-busy)\b", low_content):
            state_hits["loading"].append(path)
        if re.search(r"\b(empty|no\s+\w+\s+found|emptystate|placeholder)\b", low_content):
            state_hits["empty"].append(path)
        if re.search(r"\b(error|onerror|errormessage|retry|fallback|try\s+again)\b", low_content):
            state_hits["error"].append(path)

        a11y_counts["aria_attributes"] += len(re.findall(r"\baria-[a-z-]+\b", low_content))
        a11y_counts["alt_attributes"] += len(re.findall(r"\balt\s*=", low_content))
        a11y_counts["prefers_reduced_motion"] += len(re.findall(r"prefers-reduced-motion", low_content))
        a11y_counts["focus_visible"] += len(re.findall(r"focus-visible", low_content))

        if re.search(r"<div[^>]*\bonClick\b", content) and "role=" not in content:
            a11y_risks.append(f"{path}: clickable <div> without explicit role/keyboard handler")
        if "user-scalable=no" in low_content or "maximum-scale=1" in low_content:
            a11y_risks.append(f"{path}: viewport zoom restriction (WCAG 1.4.4 risk)")
        if re.search(r"<img(?![^>]*\balt=)[^>]*>", content, re.I):
            a11y_risks.append(f"{path}: <img> missing alt attribute")
        if re.search(r"outline\s*:\s*(?:none|0)\b", low_content) and "focus-visible" not in low_content:
            a11y_risks.append(f"{path}: outline removed without visible focus replacement")

    return {
        "state_coverage": {k: sorted(set(v))[:30] for k, v in state_hits.items()},
        "accessibility_signals": dict(a11y_counts),
        "accessibility_risks": a11y_risks[:40],
    }


def inspect_repository(source: Path) -> Dict[str, object]:
    """Run full deterministic repository inspection and return structured summary."""
    text_files: Dict[str, str] = {}
    all_files: List[str] = []
    ext_counts: Counter = Counter()

    for rel, raw in iter_source_files(source):
        all_files.append(rel)
        ext = Path(rel).suffix.lower() or "<no-ext>"
        ext_counts[ext] += 1
        if raw is not None:
            text_files[rel] = raw.decode("utf-8", errors="replace")

    stacks, deps, entries = detect_stacks_and_deps(text_files)
    screens = discover_routes_and_screens(text_files)
    components, tokens = discover_components_and_tokens(text_files)
    backend = discover_apis_models_auth(text_files)
    ux_states = discover_states_and_a11y(text_files)

    docs_found = [
        p for p in sorted(text_files.keys())
        if Path(p).suffix.lower() in {".md", ".mdx"} or "readme" in Path(p).name.lower()
    ]

    return {
        "schema_version": "1.0.0",
        "inspected_at": datetime.now(timezone.utc).isoformat(),
        "source": str(source),
        "stats": {
            "total_files": len(all_files),
            "text_files_inspected": len(text_files),
            "top_extensions": dict(ext_counts.most_common(15)),
        },
        "tech_stack": stacks,
        "dependencies": deps[:100],
        "entry_points": entries,
        "documentation_files": docs_found[:30],
        "screens_and_routes": screens,
        "components": components,
        "design_tokens": tokens,
        "backend_and_roles": backend,
        "ux_states_and_accessibility": ux_states,
        "evidence_note": (
            "All items above were observed directly in source files. "
            "Human verification is still required to classify partial stubs vs. live features."
        ),
    }


def render_markdown_report(summary: Dict[str, object]) -> str:
    """Render an initial discovery Markdown draft from structured findings."""
    lines = [
        "# Automated Repository Discovery Raw Report",
        "",
        f"- **Source**: `{summary['source']}`",
        f"- **Inspected At**: `{summary['inspected_at']}`",
        f"- **Total Files**: `{summary['stats']['total_files']}`",
        f"- **Detected Stack**: {', '.join(summary['tech_stack']) or 'Undetermined'}",
        "",
        "## 1. Screens & Routes Observed",
        "",
        "| Name | Route | Kind | Source |",
        "|---|---|---|---|",
    ]
    for scr in summary["screens_and_routes"]:
        lines.append(f"| `{scr['name']}` | `{scr['route']}` | `{scr['kind']}` | `{scr['source']}` |")
    if not summary["screens_and_routes"]:
        lines.append("| _None automatically detected_ | - | - | Inspect entry files manually |")

    lines.extend([
        "",
        "## 2. Components & Design Tokens",
        "",
        f"- **Components Detected**: `{len(summary['components'])}`",
        f"- **Token Files**: {', '.join(f'`{t}`' for t in summary['design_tokens']['token_files']) or 'None'}",
        f"- **CSS Custom Properties**: `{len(summary['design_tokens']['css_custom_properties'])}`",
        f"- **Fonts**: {', '.join(summary['design_tokens']['font_families']) or 'None explicitly declared'}",
        "",
        "## 3. Roles, Models & APIs",
        "",
        f"- **Role Signals**: {', '.join(summary['backend_and_roles']['role_signals']) or 'None detected'}",
        f"- **Data Models**: {', '.join(summary['backend_and_roles']['data_models']) or 'None detected'}",
        f"- **API Signals**: {', '.join(summary['backend_and_roles']['api_signals']) or 'None detected'}",
        "",
        "## 4. UX States & Accessibility Signals",
        "",
        f"- **Loading State Files**: `{len(summary['ux_states_and_accessibility']['state_coverage']['loading'])}`",
        f"- **Empty State Files**: `{len(summary['ux_states_and_accessibility']['state_coverage']['empty'])}`",
        f"- **Error State Files**: `{len(summary['ux_states_and_accessibility']['state_coverage']['error'])}`",
        f"- **Accessibility Risks Flagged**: `{len(summary['ux_states_and_accessibility']['accessibility_risks'])}`",
    ])
    for risk in summary["ux_states_and_accessibility"]["accessibility_risks"]:
        lines.append(f"  - {risk}")
    lines.append("")
    return "\n".join(lines)


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Inspect a project directory or ZIP archive for UX/UI & architecture facts.")
    parser.add_argument("source", help="Path to local project directory or .zip archive.")
    parser.add_argument("--output-dir", default="project-output/01-discovery", help="Output directory for JSON and Markdown reports.")
    args = parser.parse_args(argv)

    source = Path(args.source).resolve()
    out_dir = Path(args.output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    summary = inspect_repository(source)
    (out_dir / "discovery-summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    (out_dir / "repository-audit-raw.md").write_text(render_markdown_report(summary), encoding="utf-8")
    print(f"Discovery complete -> {out_dir / 'discovery-summary.json'} ({summary['stats']['total_files']} files)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
