#!/usr/bin/env python3
"""Validate case study artifacts, evidence traceability, anti-fabrication rules,
and compute the 100-point Quality Scorecard.

Pure Python 3 standard library implementation.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

SKILL_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_PROJECT_SCHEMA = SKILL_ROOT / "schemas" / "project-data.schema.json"
DEFAULT_EVIDENCE_SCHEMA = SKILL_ROOT / "schemas" / "evidence.schema.json"


def validate_against_schema(data: Any, schema: Dict[str, Any], path: str = "$") -> List[str]:
    """Validate JSON-like Python objects against a Draft 2020-12 schema subset."""
    errors: List[str] = []
    expected_type = schema.get("type")

    if expected_type == "object":
        if not isinstance(data, dict):
            return [f"{path}: expected object, got {type(data).__name__}"]
        for req in schema.get("required", []):
            if req not in data:
                errors.append(f"{path}: missing required property `{req}`")
        props = schema.get("properties", {})
        for k, v in data.items():
            if k in props:
                errors.extend(validate_against_schema(v, props[k], f"{path}.{k}"))
            elif schema.get("additionalProperties") is False:
                errors.append(f"{path}: unexpected property `{k}`")
    elif expected_type == "array":
        if not isinstance(data, list):
            return [f"{path}: expected array, got {type(data).__name__}"]
        min_items = schema.get("minItems")
        if min_items is not None and len(data) < min_items:
            errors.append(f"{path}: expected at least {min_items} item(s), got {len(data)}")
        item_schema = schema.get("items")
        if isinstance(item_schema, dict):
            for idx, item in enumerate(data):
                errors.extend(validate_against_schema(item, item_schema, f"{path}[{idx}]"))
    elif expected_type == "string":
        if not isinstance(data, str):
            return [f"{path}: expected string, got {type(data).__name__}"]
        min_len = schema.get("minLength")
        if min_len is not None and len(data.strip()) < min_len:
            errors.append(f"{path}: string length {len(data.strip())} < minLength {min_len}")
        pattern = schema.get("pattern")
        if pattern and not re.search(pattern, data):
            errors.append(f"{path}: `{data}` does not match pattern `{pattern}`")
    elif expected_type == "boolean":
        if not isinstance(data, bool):
            return [f"{path}: expected boolean, got {type(data).__name__}"]
    elif expected_type in {"number", "integer"}:
        if expected_type == "integer" and (not isinstance(data, int) or isinstance(data, bool)):
            return [f"{path}: expected integer, got {type(data).__name__}"]
        if expected_type == "number" and (not isinstance(data, (int, float)) or isinstance(data, bool)):
            return [f"{path}: expected number, got {type(data).__name__}"]

    if "enum" in schema and data not in schema["enum"]:
        errors.append(f"{path}: value `{data}` not in allowed enum {schema['enum']}")
    return errors


def check_cross_references(project_data: Dict[str, Any], evidence_data: Dict[str, Any]) -> Tuple[List[str], List[str]]:
    """Verify evidence ID links and truthfulness alignment across JSON artifacts."""
    errors: List[str] = []
    warnings: List[str] = []

    claims_by_id = {c["id"]: c for c in evidence_data.get("claims", []) if isinstance(c, dict) and "id" in c}
    for eid in project_data.get("evidence_ids", []):
        if eid not in claims_by_id:
            errors.append(f"project-data references undefined evidence_id `{eid}`")

    outcomes = project_data.get("outcomes", {})
    val_done = outcomes.get("validation_performed", False)
    for idx, item in enumerate(outcomes.get("items", [])):
        status = item.get("verification_status")
        eid = item.get("evidence_id")
        if eid and eid not in claims_by_id:
            errors.append(f"outcomes.items[{idx}] references undefined evidence_id `{eid}`")
        if not val_done and status == "verified":
            # Only acceptable if backed by repo_evidence or supplied_document in register
            claim = claims_by_id.get(eid, {})
            if claim.get("source_type") not in {"repo_evidence", "supplied_document"}:
                errors.append(
                    f"outcomes.items[{idx}] marked `verified` while validation_performed=false without repo/document evidence"
                )
        if status == "verified" and not eid:
            warnings.append(f"outcomes.items[{idx}] marked `verified` without explicit `evidence_id`")

    # Verify non-hypothesis user segments have research evidence
    research_claims = [
        c for c in claims_by_id.values()
        if c.get("category") == "user_research" and c.get("source_type") in {"supplied_document", "user_input", "verified_public_source"}
    ]
    for seg in project_data.get("user_segments", []):
        if seg.get("is_hypothesis") is False and not research_claims:
            errors.append(
                f"User segment `{seg.get('name')}` has is_hypothesis=false, but evidence register lacks verified `user_research` evidence."
            )

    return errors, warnings


def analyze_case_study_markdown(
    md_text: str,
    project_data: Optional[Dict[str, Any]] = None,
    evidence_data: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    """Audit Markdown structure, ownership clarity, anti-fabrication guards, and compute 100-pt scorecard."""
    low = md_text.lower()
    headings = re.findall(r"^(#{1,4})\s+(.+)$", md_text, flags=re.M)
    heading_text = " ".join(h[1].lower() for h in headings)
    word_count = len(re.findall(r"\b\w+\b", md_text))

    anti_fabrication_errors: List[str] = []
    warnings: List[str] = []
    gaps: List[str] = []

    # 1. Ownership ("I" vs "we") check
    has_i = bool(re.search(r"\b(i|my|me)\b", low))
    has_we = bool(re.search(r"\b(we|our|team)\b", low))
    has_role_section = bool(re.search(r"\b(role|what i owned|my contribution|responsibilities)\b", low))

    # 2. Check for tool-list-only summaries
    if re.search(r"(process|what i did)[^\n]*\n+(?:[a-zA-Z0-9\s]+,\s*){4,}[a-zA-Z0-9\s]+\.?\s*$", md_text, re.I | re.M):
        warnings.append("Detected comma-separated tool/deliverable list without decision narrative.")

    # 3. Check image alt texts
    images = re.findall(r"!\[([^\]]*)\]\(([^)]+)\)", md_text)
    empty_alts = [src for alt, src in images if not alt.strip()]
    if empty_alts:
        warnings.append(f"{len(empty_alts)} Markdown image(s) have empty alt descriptions.")

    # 4. Truthfulness cross-check against evidence register
    claims = (evidence_data or {}).get("claims", [])
    has_interview_evidence = any(
        c.get("category") == "user_research" and c.get("source_type") in {"supplied_document", "user_input", "verified_public_source"}
        and c.get("verification_status") in {"verified", "user_reported"}
        for c in claims
    )
    has_verified_metric = any(
        c.get("category") == "validation_or_metric"
        and c.get("verification_status") in {"verified", "user_reported"}
        for c in claims
    )

    # Detect claims of running user interviews or usability tests without evidence
    if claims:
        if not has_interview_evidence:
            if re.search(r"\b(i|we)\s+(?:interviewed|conducted\s+\d+\s+interviews|surveyed\s+\d+|ran\s+(?:\d+\s+|a\s+)?(?:\d+-user\s+)?usability\s+tests?)\b", low):
                anti_fabrication_errors.append(
                    "Case study claims primary interviews/surveys/usability tests, but evidence register contains no verified `user_research` proof."
                )
        if not has_verified_metric:
            # Look for post-launch metric lift claims outside explicit hypothesis/benchmark contexts
            for sent in re.split(r"(?<=[.!?])\s+", md_text):
                sl = sent.lower()
                if re.search(r"\b(increased|reduced|improved|boosted|grew|conversion|retention|task completion)\b", sl) and re.search(r"\b\d+(?:\.\d+)?%|\b\d+x\b", sl):
                    if not re.search(r"\b(hypothesis|expected|target|goal|benchmark|would|not yet|unvalidated|codebase|tokens?|contrast|wcag|variants?)\b", sl):
                        anti_fabrication_errors.append(
                            f"Unverified outcome percentage/multiplier claim detected without verified metric evidence: `{sent.strip()[:140]}`"
                        )

    # Score categories (Total 100)
    scorecard: Dict[str, Dict[str, Any]] = {}

    # 1. Product Understanding (15)
    pu = 0
    if word_count >= 350 and re.search(r"\b(overview|platform|product|users?|category)\b", low):
        pu += 6
    if project_data and len(project_data.get("classification_summary", {}).get("features", [])) >= 2:
        pu += 5
    elif re.search(r"\b(implemented|partially implemented|workflow|architecture)\b", low):
        pu += 4
    if re.search(r"\b(business|value proposition|revenue|retention|adoption|efficiency)\b", low):
        pu += 4
    scorecard["product_understanding"] = {"score": min(15, pu), "max": 15}

    # 2. Problem Framing (10)
    pf = 0
    if "problem" in heading_text or "challenge" in heading_text:
        pf += 4
    if re.search(r"\b(how might we|hmw|problem statement|design challenge)\b", low):
        pf += 3
    if re.search(r"\b(constraint|limitation|legacy|compatibility|budget|timeline)\b", low):
        pf += 3
    scorecard["problem_framing"] = {"score": min(10, pf), "max": 10}

    # 3. Research Quality (10)
    rq = 0
    if re.search(r"\b(research|discovery|audit|heuristic|competitive|benchmark)\b", low):
        rq += 5
    if re.search(r"\b(insight|finding|gap|proto-persona|hypothesis|interview)\b", low):
        rq += 5
    if not has_interview_evidence and not re.search(r"\b(gap|no direct|not conducted|proto-persona|hypothesis|codebase audit)\b", low):
        rq = max(0, rq - 4)
        gaps.append("Research transparency: explicitly state missing primary user research and label proto-personas as hypotheses.")
    scorecard["research_quality"] = {"score": min(10, rq), "max": 10}

    # 4. UX Reasoning (15)
    ux = 0
    if re.search(r"\b(journey|flow|sitemap|information architecture|\bia\b|service blueprint)\b", low):
        ux += 5
    if "```mermaid" in low or re.search(r"\b(edge case|rule|empty state|loading state|error state)\b", low):
        ux += 5
    if re.search(r"\b(accessibility|wcag|contrast|keyboard|focus|screen reader|target size|progressive disclosure)\b", low):
        ux += 5
    scorecard["ux_reasoning"] = {"score": min(15, ux), "max": 15}

    # 5. Design Decisions (15)
    dd = 0
    if re.search(r"\b(decision|trade-off|tradeoff|alternative|option|considered|exploration)\b", low):
        dd += 6
    if re.search(r"\b(rejected|dropped|did not|avoided|instead of|pivoted|rather than)\b", low):
        dd += 6
    if project_data and len(project_data.get("design_decisions", [])) >= 2:
        dd += 3
    elif re.search(r"\b(reconstructed|historical|rationale)\b", low):
        dd += 3
    scorecard["design_decisions"] = {"score": min(15, dd), "max": 15}

    # 6. UI Presentation (10)
    ui = 0
    if re.search(r"\b(typography|color|palette|token|spacing|grid|component)\b", low):
        ui += 5
    if images or re.search(r"\b(caption|mockup|screenshot|visual system|wireframe|high-fidelity)\b", low):
        ui += 5
    scorecard["ui_presentation"] = {"score": min(10, ui), "max": 10}

    # 7. Outcome and Impact (10)
    oi = 0
    if re.search(r"\b(impact|outcome|result|heart|metric|task success|validation)\b", low):
        oi += 5
    if has_verified_metric:
        oi += 5
    elif re.search(r"\b(unvalidated|hypothesis|measurement plan|proposed test|gsm)\b", low):
        oi += 4
        gaps.append("Outcome proof: real post-launch metrics / usability testing not yet collected (honestly labeled as hypothesis).")
    scorecard["outcome_and_impact"] = {"score": min(10, oi), "max": 10}

    # 8. Storytelling (10)
    st = 0
    if has_i and has_role_section:
        st += 4
    if has_we or re.search(r"\b(solo|independent|collaborat|engineer|pm)\b", low):
        st += 2
    if re.search(r"\b(learning|reflection|takeaway|improve next|limitation)\b", low) and len(headings) >= 6:
        st += 4
    scorecard["storytelling"] = {"score": min(10, st), "max": 10}

    # 9. Accuracy and Evidence (5)
    ae = 5
    if anti_fabrication_errors:
        ae = 0
    elif not claims:
        ae = 2
        gaps.append("Supply an `evidence-register.json` to reach full 5/5 evidence traceability.")
    scorecard["accuracy_and_evidence"] = {"score": ae, "max": 5}

    total_score = sum(v["score"] for v in scorecard.values())
    if not has_i:
        warnings.append("Missing clear first-person ('I'/'my') ownership statements.")
    if not re.search(r"\b(rejected|dropped|instead of|alternative|pivoted)\b", low):
        gaps.append("Explicitly explain rejected alternatives and trade-offs.")

    return {
        "word_count": word_count,
        "heading_count": len(headings),
        "image_count": len(images),
        "scorecard": scorecard,
        "total_score": total_score,
        "target_met": total_score >= 85 and not anti_fabrication_errors,
        "anti_fabrication_errors": anti_fabrication_errors,
        "warnings": warnings,
        "gaps": gaps,
    }


def render_validation_report(res: Dict[str, Any]) -> str:
    md_audit = res.get("markdown_audit") or {}
    lines = [
        "# Case Study Validation & Quality Scorecard Report",
        "",
        f"- **Valid Schemas & Cross-Refs**: `{res['schemas_valid']}`",
        f"- **Quality Scorecard**: `{md_audit.get('total_score', 0)} / 100` (Target >= 85: `{md_audit.get('target_met', False)}`)",
        "",
        "## Scorecard Breakdown",
        "",
        "| Category | Score | Max |",
        "|---|---:|---:|",
    ]
    for cat, val in (md_audit.get("scorecard") or {}).items():
        lines.append(f"| `{cat}` | {val['score']} | {val['max']} |")

    lines.extend(["", "## Errors (Must Fix)", ""])
    all_errors = res["schema_errors"] + res["cross_ref_errors"] + md_audit.get("anti_fabrication_errors", [])
    for err in all_errors:
        lines.append(f"- {err}")
    if not all_errors:
        lines.append("- None")

    lines.extend(["", "## Warnings & Improvement Gaps", ""])
    all_notes = res["cross_ref_warnings"] + md_audit.get("warnings", []) + md_audit.get("gaps", [])
    for note in all_notes:
        lines.append(f"- {note}")
    if not all_notes:
        lines.append("- None")
    lines.append("")
    return "\n".join(lines)


def validate_bundle(
    case_study_path: Optional[Path] = None,
    project_data_path: Optional[Path] = None,
    evidence_path: Optional[Path] = None,
    project_schema_path: Path = DEFAULT_PROJECT_SCHEMA,
    evidence_schema_path: Path = DEFAULT_EVIDENCE_SCHEMA,
) -> Dict[str, Any]:
    schema_errors: List[str] = []
    cross_ref_errors: List[str] = []
    cross_ref_warnings: List[str] = []
    project_data: Optional[Dict[str, Any]] = None
    evidence_data: Optional[Dict[str, Any]] = None

    if project_data_path:
        project_data = json.loads(project_data_path.read_text(encoding="utf-8"))
        p_schema = json.loads(project_schema_path.read_text(encoding="utf-8"))
        schema_errors.extend(validate_against_schema(project_data, p_schema, "$project"))

    if evidence_path:
        evidence_data = json.loads(evidence_path.read_text(encoding="utf-8"))
        e_schema = json.loads(evidence_schema_path.read_text(encoding="utf-8"))
        schema_errors.extend(validate_against_schema(evidence_data, e_schema, "$evidence"))

    if project_data is not None and evidence_data is not None:
        ce, cw = check_cross_references(project_data, evidence_data)
        cross_ref_errors.extend(ce)
        cross_ref_warnings.extend(cw)

    markdown_audit = None
    if case_study_path:
        md_text = case_study_path.read_text(encoding="utf-8")
        markdown_audit = analyze_case_study_markdown(md_text, project_data, evidence_data)

    schemas_valid = len(schema_errors) == 0 and len(cross_ref_errors) == 0
    anti_fab = (markdown_audit or {}).get("anti_fabrication_errors", [])
    passed = schemas_valid and len(anti_fab) == 0

    return {
        "passed": passed,
        "schemas_valid": schemas_valid,
        "schema_errors": schema_errors,
        "cross_ref_errors": cross_ref_errors,
        "cross_ref_warnings": cross_ref_warnings,
        "markdown_audit": markdown_audit,
    }


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Validate case study Markdown, project data, and evidence register.")
    parser.add_argument("--case-study", help="Path to Markdown case study file.")
    parser.add_argument("--project-data", help="Path to project-data.json.")
    parser.add_argument("--evidence", help="Path to evidence-register.json.")
    parser.add_argument("--output", help="Optional path to write Markdown validation report.")
    parser.add_argument("--min-score", type=int, default=0, help="Fail with exit code 1 if score is below threshold.")
    args = parser.parse_args(argv)

    if not any([args.case_study, args.project_data, args.evidence]):
        parser.error("Provide at least one of --case-study, --project-data, or --evidence.")

    result = validate_bundle(
        case_study_path=Path(args.case_study) if args.case_study else None,
        project_data_path=Path(args.project_data) if args.project_data else None,
        evidence_path=Path(args.evidence) if args.evidence else None,
    )

    report_md = render_validation_report(result)
    if args.output:
        out = Path(args.output)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(report_md, encoding="utf-8")

    score = (result.get("markdown_audit") or {}).get("total_score", 0)
    print(json.dumps({
        "passed": result["passed"],
        "schemas_valid": result["schemas_valid"],
        "score": score,
        "errors": result["schema_errors"] + result["cross_ref_errors"] + ((result.get("markdown_audit") or {}).get("anti_fabrication_errors", [])),
    }, indent=2))

    if not result["passed"]:
        return 1
    if args.min_score and result.get("markdown_audit") and score < args.min_score:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
