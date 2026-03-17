#!/usr/bin/env python3
from __future__ import annotations

import argparse
import os
import posixpath
import re
from pathlib import Path
from typing import Optional, Tuple

REPO_ROOT = Path.cwd()

# Old .ai locations -> new canonical locations
MOVE_MAP: dict[str, str] = {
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

# Paths we do not rewrite automatically
SKIP_TARGETS = {
    ".ai/adr/adr_001_v1.md",
}

# Markdown inline links/images: [text](dest) and ![alt](dest)
INLINE_LINK_RE = re.compile(r'(!?\[[^\]]*\])\(([^)]+)\)')

# Markdown reference definitions: [id]: dest "optional title"
REF_DEF_RE = re.compile(
    r'^(\s{0,3}\[[^\]]+\]:\s*)(\S+)(\s+(?:"[^"]*"|\'[^\']*\'|\([^)]+\)))?\s*$',
    re.MULTILINE,
)

EXTERNAL_PREFIXES = (
    "http://",
    "https://",
    "mailto:",
    "tel:",
    "data:",
    "javascript:",
)

def is_external_or_special(target: str) -> bool:
    t = target.strip()
    if not t:
        return True
    if t.startswith(EXTERNAL_PREFIXES):
        return True
    if t.startswith("#"):
        return True
    return False

def split_target_anchor_title(raw: str) -> Tuple[str, str, str]:
    """
    Split a markdown link target payload into:
    - path part
    - anchor part (including leading #, if any)
    - trailing title part (including leading whitespace, if any)

    Examples:
      foo/bar.md#sec "Title"
      ./baz.md
      <docs/file.md#x>
    """
    s = raw.strip()

    # Handle angle-bracket wrapped destination
    wrapped = False
    if s.startswith("<") and ">" in s:
        end = s.find(">")
        core = s[1:end]
        trailing = s[end + 1 :]
        wrapped = True
    else:
        # Split off optional title by first whitespace
        m = re.match(r'^(\S+)(.*)$', s)
        if not m:
            return s, "", ""
        core = m.group(1)
        trailing = m.group(2)

    # Split anchor from core
    if "#" in core:
        path_part, anchor = core.split("#", 1)
        anchor_part = "#" + anchor
    else:
        path_part = core
        anchor_part = ""

    if wrapped:
        path_part = f"<{path_part}>"
        # If wrapped and had anchor inside the wrapper originally, preserve that later by rebuilding
        # via unwrap/rewrap below.
        if anchor_part:
            # anchor belongs inside the angle wrapper, so we'll handle in rebuild
            pass

    return path_part, anchor_part, trailing

def unwrap_angle(s: str) -> Tuple[str, bool]:
    s = s.strip()
    if s.startswith("<") and s.endswith(">"):
        return s[1:-1], True
    return s, False

def normalize_repo_rel(path_str: str, current_file_rel: str) -> Optional[str]:
    """
    Resolve a markdown link path into a repo-relative POSIX path, if internal.
    """
    if is_external_or_special(path_str):
        return None

    unwrapped, _ = unwrap_angle(path_str)

    # Ignore absolute filesystem-style paths or site-root links.
    if unwrapped.startswith("/"):
        return None

    current_dir = posixpath.dirname(current_file_rel)

    # Resolve relative to current file directory
    candidate = posixpath.normpath(posixpath.join(current_dir, unwrapped))

    # Normalize away leading ./ if any
    candidate = candidate.lstrip("./") if candidate.startswith("./") else candidate

    return candidate

def relative_posix(from_file_rel: str, to_file_rel: str) -> str:
    from_dir = posixpath.dirname(from_file_rel)
    rel = posixpath.relpath(to_file_rel, start=from_dir)
    return rel

def rewrite_target_for_file(raw_target: str, current_file_rel: str) -> Tuple[str, bool]:
    """
    Rewrite one markdown target payload if it points at an old .ai path.
    Returns: (new_target, changed)
    """
    stripped = raw_target.strip()
    if is_external_or_special(stripped):
        return raw_target, False

    path_part, anchor_part, trailing_title = split_target_anchor_title(raw_target)
    path_only, was_wrapped = unwrap_angle(path_part)

    resolved = normalize_repo_rel(path_only, current_file_rel)
    if not resolved:
        return raw_target, False

    if resolved in SKIP_TARGETS:
        return raw_target, False

    if resolved not in MOVE_MAP:
        return raw_target, False

    new_repo_rel = MOVE_MAP[resolved]
    new_rel = relative_posix(current_file_rel, new_repo_rel)

    if was_wrapped:
        rebuilt_core = f"<{new_rel}{anchor_part}>"
    else:
        rebuilt_core = f"{new_rel}{anchor_part}"

    new_target = rebuilt_core + trailing_title
    return new_target, new_target != raw_target

def rewrite_inline_links(text: str, current_file_rel: str) -> Tuple[str, int]:
    count = 0

    def repl(match: re.Match[str]) -> str:
        nonlocal count
        label = match.group(1)
        target = match.group(2)
        new_target, changed = rewrite_target_for_file(target, current_file_rel)
        if changed:
            count += 1
        return f"{label}({new_target})"

    return INLINE_LINK_RE.sub(repl, text), count

def rewrite_reference_links(text: str, current_file_rel: str) -> Tuple[str, int]:
    count = 0

    def repl(match: re.Match[str]) -> str:
        nonlocal count
        prefix = match.group(1)
        target = match.group(2)
        suffix = match.group(3) or ""
        combined = target + suffix
        new_target, changed = rewrite_target_for_file(combined, current_file_rel)
        if changed:
            count += 1

        # Split path/title again to keep the prefix formatting stable
        path_part, anchor_part, trailing_title = split_target_anchor_title(new_target)
        return f"{prefix}{path_part}{anchor_part}{trailing_title}"

    return REF_DEF_RE.sub(repl, text), count

def find_markdown_files(root: Path) -> list[Path]:
    files: list[Path] = []
    for p in root.rglob("*.md"):
        if ".git" in p.parts:
            continue
        files.append(p)
    return sorted(files)

def process_file(path: Path, apply: bool) -> Tuple[int, bool]:
    original = path.read_text(encoding="utf-8")
    current_file_rel = path.relative_to(REPO_ROOT).as_posix()

    text, c1 = rewrite_inline_links(original, current_file_rel)
    text, c2 = rewrite_reference_links(text, current_file_rel)
    total = c1 + c2

    changed = text != original
    if changed and apply:
        path.write_text(text, encoding="utf-8")

    return total, changed

def main() -> int:
    parser = argparse.ArgumentParser(
        description="Rewrite markdown links that still point at old .ai/* paths."
    )
    parser.add_argument(
        "--apply",
        action="store_true",
        help="Actually rewrite files. Without this, runs in dry mode.",
    )
    parser.add_argument(
        "--root",
        default=".",
        help="Repo root to scan from. Default: current directory.",
    )
    args = parser.parse_args()

    root = Path(args.root).resolve()
    if root != REPO_ROOT:
        print("Please run this script from the repo root for correct path resolution.", file=sys.stderr)
        return 1

    files = find_markdown_files(root)
    files_changed = 0
    links_changed = 0

    for md in files:
        total, changed = process_file(md, apply=args.apply)
        if total > 0:
            print(f"{'REWRITE' if args.apply else 'WOULD REWRITE'} {md.relative_to(root)}: {total} link(s)")
            links_changed += total
        if changed:
            files_changed += 1

    print()
    print(f"Markdown files scanned: {len(files)}")
    print(f"Files {'changed' if args.apply else 'that would change'}: {files_changed}")
    print(f"Links {'rewritten' if args.apply else 'that would be rewritten'}: {links_changed}")

    return 0

if __name__ == "__main__":
    raise SystemExit(main())
