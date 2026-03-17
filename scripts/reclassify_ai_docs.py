#!/usr/bin/env python3
from __future__ import annotations

import argparse
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import sys

REPO_ROOT = Path.cwd()
AI_ROOT = REPO_ROOT / ".ai"

# Exact move map based on the current public repo snapshot.
# Keys are repo-relative source paths.
# Values are repo-relative destination paths.
EXACT_MAP: dict[str, str] = {
    # DEV / requirements
    ".ai/PROJECT_CONTEXT.md": "docs/dev/requirements/project_context_v1.md",
    ".ai/PROJECT_CONTEXT_ARDTIRE_CIVIC_GOVERNANCE_PLATFORM_V2.md": "docs/dev/requirements/project_context_v2.md",
    ".ai/api_surface_v1.md": "docs/dev/requirements/api_surface_v1.md",
    ".ai/database_schema_blueprint_v1.md": "docs/dev/requirements/database_schema_blueprint_v1.md",
    ".ai/domain_model_v1.md": "docs/dev/requirements/domain_model_v1.md",
    ".ai/event_model_v1.md": "docs/dev/requirements/event_model_v1.md",
    ".ai/information_architecture_v1.md": "docs/dev/requirements/information_architecture_v1.md",
    ".ai/permissions_matrix_v1.md": "docs/dev/requirements/permissions_matrix_v1.md",
    ".ai/screen_inventory_v1.md": "docs/dev/requirements/screen_inventory_v1.md",
    ".ai/user_flows_v1.md": "docs/dev/requirements/user_flows_v1.md",

    # DEV / architecture
    ".ai/frontend_app_blueprint_v1.md": "docs/dev/architecture/frontend_app_blueprint_v1.md",
    ".ai/service_boundaries_v1.md": "docs/dev/architecture/service_boundaries_v1.md",

    # AI / tasks
    ".ai/CURRENT_TASK_API_IMPLEMENTATION.md": "docs/ai/tasks/CURRENT_TASK_API_IMPLEMENTATION.md",
    ".ai/CURRENT_TASK_DOMAIN_MODEL.md": "docs/ai/tasks/CURRENT_TASK_DOMAIN_MODEL.md",
    ".ai/CURRENT_TASK_FOUNDATION.md": "docs/ai/tasks/CURRENT_TASK_FOUNDATION.md",
    ".ai/CURRENT_TASK_TESTING_AND_HARDENING.md": "docs/ai/tasks/CURRENT_TASK_TESTING_AND_HARDENING.md",
    ".ai/CURRENT_TASK_V2.md": "docs/ai/tasks/CURRENT_TASK_V2.md",
    ".ai/CURRENT_TASK_WEB_APP.md": "docs/ai/tasks/CURRENT_TASK_WEB_APP.md",

    # AI / handoff
    ".ai/HANDOVER_MANIFEST.md": "docs/ai/handoff/HANDOVER_MANIFEST.md",

    # AI / prompts
    ".ai/MASTER_OPERATING_PROMPT_V2.md": "docs/ai/prompts/MASTER_OPERATING_PROMPT_V2.md",
    ".ai/MERGED_MASTER_PROMPT_V2_SINGLE_FILE.md": "docs/ai/prompts/MERGED_MASTER_PROMPT_V2_SINGLE_FILE.md",
    ".ai/PORTABLE_SYSTEM_PROMPT.md": "docs/ai/prompts/PORTABLE_SYSTEM_PROMPT.md",
    ".ai/run-files.md": "docs/ai/prompts/run-files.md",
    ".ai/v2-prompt-system.md": "docs/ai/prompts/v2-prompt-system.md",

    # AI / prompts / run
    ".ai/RUN_API_BATCH_01.md": "docs/ai/prompts/run/RUN_API_BATCH_01.md",
    ".ai/RUN_API_BATCH_02.md": "docs/ai/prompts/run/RUN_API_BATCH_02.md",
    ".ai/RUN_AUTH_INTEGRATION_BATCH_01.md": "docs/ai/prompts/run/RUN_AUTH_INTEGRATION_BATCH_01.md",
    ".ai/RUN_CMS_BATCH_01.md": "docs/ai/prompts/run/RUN_CMS_BATCH_01.md",
    ".ai/RUN_DOMAIN_BATCH_01.md": "docs/ai/prompts/run/RUN_DOMAIN_BATCH_01.md",
    ".ai/RUN_DOMAIN_BATCH_02.md": "docs/ai/prompts/run/RUN_DOMAIN_BATCH_02.md",
    ".ai/RUN_FINAL_COMPLETENESS_REVIEW.md": "docs/ai/prompts/run/RUN_FINAL_COMPLETENESS_REVIEW.md",
    ".ai/RUN_FOUNDATION_KICKOFF.md": "docs/ai/prompts/run/RUN_FOUNDATION_KICKOFF.md",
    ".ai/RUN_HARDENING_AUDIT.md": "docs/ai/prompts/run/RUN_HARDENING_AUDIT.md",
    ".ai/RUN_WEB_BATCH_01.md": "docs/ai/prompts/run/RUN_WEB_BATCH_01.md",
    ".ai/RUN_WEB_BATCH_02.md": "docs/ai/prompts/run/RUN_WEB_BATCH_02.md",

    # AI / plans
    ".ai/PHASE_EXIT_CHECKLISTS.md": "docs/ai/plans/PHASE_EXIT_CHECKLISTS.md",

    # AI / context
    ".ai/README.ardtire.md": "docs/ai/context/README.ardtire.md",
    ".ai/README.md": "docs/ai/context/AI_ASSISTANT_OPERATING_GUIDE.md",
    ".ai/initial-ranking.md": "docs/ai/context/initial-ranking.md",

    # AI / tutorial
    ".ai/instructions-for-user.md": "docs/ai/tutorial/instructions-for-user.md",

    # AI / rules
    ".ai/rules_v1.md": "docs/ai/rules/rules_v1.md",

    # AI / templates
    ".ai/templates/framework_audit_v1.md": "docs/ai/templates/framework_audit_v1.md",
}

# Explicit skip list.
SKIP: dict[str, str] = {
    ".ai/adr/adr_001_v1.md": "empty file; fill or delete manually",
}

def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()

def is_git_repo(root: Path) -> bool:
    return (root / ".git").exists()

def is_tracked(path: Path) -> bool:
    try:
        subprocess.run(
            ["git", "ls-files", "--error-unmatch", str(path)],
            cwd=REPO_ROOT,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            check=True,
        )
        return True
    except subprocess.CalledProcessError:
        return False

def git_mv(src: Path, dst: Path) -> None:
    subprocess.run(["git", "mv", str(src), str(dst)], cwd=REPO_ROOT, check=True)

def git_rm(src: Path) -> None:
    subprocess.run(["git", "rm", str(src)], cwd=REPO_ROOT, check=True)

def classify(src_rel: str) -> tuple[str, str | None, str]:
    if src_rel in SKIP:
        return ("SKIP", None, SKIP[src_rel])
    if src_rel in EXACT_MAP:
        dest = EXACT_MAP[src_rel]
        tag = "DEV" if dest.startswith("docs/dev/") else "AI"
        return (tag, dest, "exact-map")
    # Fallback heuristics for unexpected future files.
    name = Path(src_rel).name
    lower = name.lower()

    if name.startswith("CURRENT_TASK_"):
        return ("AI", f"docs/ai/tasks/{name}", "heuristic-current-task")
    if name.startswith("RUN_"):
        return ("AI", f"docs/ai/prompts/run/{name}", "heuristic-run")
    if "prompt" in lower:
        return ("AI", f"docs/ai/prompts/{name}", "heuristic-prompt")
    if "project_context" in lower:
        return ("DEV", f"docs/dev/requirements/{name}", "heuristic-project-context")
    if lower.endswith("_v1.md") and (
        "architecture" in lower or "boundar" in lower or "frontend" in lower or "backend" in lower
    ):
        return ("DEV", f"docs/dev/architecture/{name}", "heuristic-architecture")
    if lower.endswith("_v1.md"):
        return ("DEV", f"docs/dev/requirements/{name}", "heuristic-requirements")
    return ("AI", f"docs/ai/context/{name}", "heuristic-context")

def ensure_parent(path: Path, apply: bool) -> None:
    if apply:
        path.parent.mkdir(parents=True, exist_ok=True)

def move_or_dedupe(src: Path, dst: Path, apply: bool) -> str:
    """
    Returns one of:
    - MOVED
    - DEDUPED_IDENTICAL
    - CONFLICT_EXISTS
    - NOOP
    """
    if not apply:
        if dst.exists():
            if sha256(src) == sha256(dst):
                return "WOULD_DEDUPE_IDENTICAL"
            return "WOULD_CONFLICT_EXISTS"
        return "WOULD_MOVE"

    ensure_parent(dst, apply=True)

    if dst.exists():
        if sha256(src) == sha256(dst):
            if is_git_repo(REPO_ROOT) and is_tracked(src):
                git_rm(src)
            else:
                src.unlink()
            return "DEDUPED_IDENTICAL"
        return "CONFLICT_EXISTS"

    if is_git_repo(REPO_ROOT) and is_tracked(src):
        git_mv(src, dst)
    else:
        shutil.move(str(src), str(dst))
    return "MOVED"

def main() -> int:
    parser = argparse.ArgumentParser(description="Tag and optionally move markdown files out of .ai/")
    parser.add_argument("--apply", action="store_true", help="Actually perform moves")
    parser.add_argument("--manifest", default="docs/ai_relocation_manifest.tsv", help="Write tagging manifest to this path")
    parser.add_argument("--stdout-only", action="store_true", help="Do not write manifest file")
    args = parser.parse_args()

    if not AI_ROOT.exists():
        print("ERROR: .ai directory not found at repo root.", file=sys.stderr)
        return 1

    md_files = sorted(
        p for p in AI_ROOT.rglob("*.md")
        if p.is_file()
    )

    rows: list[tuple[str, str, str, str]] = []
    # columns: tag, source, destination_or_dash, note

    for src in md_files:
        src_rel = src.relative_to(REPO_ROOT).as_posix()
        tag, dest_rel, note = classify(src_rel)

        if tag == "SKIP":
            rows.append((tag, src_rel, "-", note))
            continue

        dst = REPO_ROOT / dest_rel
        action_result = move_or_dedupe(src, dst, apply=args.apply)
        rows.append((tag, src_rel, dest_rel, f"{note}; {action_result}"))

    header = "TAG\tSOURCE\tDESTINATION\tNOTE"
    lines = [header] + ["\t".join(row) for row in rows]

    # Print tagging report
    print("\n".join(lines))

    # Write manifest
    if not args.stdout_only:
        manifest_path = REPO_ROOT / args.manifest
        if args.apply:
            manifest_path.parent.mkdir(parents=True, exist_ok=True)
        else:
            # For dry-run, still create parent if possible without being invasive.
            manifest_path.parent.mkdir(parents=True, exist_ok=True)
        manifest_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
        print(f"\nWrote manifest to: {manifest_path}")

    return 0

if __name__ == "__main__":
    raise SystemExit(main())
