#!/usr/bin/env bash
set -euo pipefail

# Reorganize documentation into:
# - docs/dev/    (canonical developer/project docs)
# - docs/ai/     (AI-operational docs)
#
# Assumptions:
# - Run from repo root.
# - Existing docs tree matches the current repo snapshot.
# - We prefer `git mv` when possible to preserve history.
#
# Optional:
#   DRY_RUN=1 ./scripts/reorganize_docs.sh

REPO_ROOT="$(pwd)"
DRY_RUN="${DRY_RUN:-0}"

say() {
  printf '%s\n' "$*"
}

run() {
  if [[ "$DRY_RUN" == "1" ]]; then
    say "[DRY RUN] $*"
  else
    eval "$@"
  fi
}

ensure_dir() {
  local dir="$1"
  if [[ ! -d "$dir" ]]; then
    run "mkdir -p \"$dir\""
  fi
}

move_file() {
  local src="$1"
  local dst="$2"

  if [[ ! -e "$src" ]]; then
    say "SKIP: $src (not found)"
    return 0
  fi

  ensure_dir "$(dirname "$dst")"

  if [[ -e "$dst" ]]; then
    say "SKIP: $dst already exists"
    return 0
  fi

  # Prefer git mv if the source is tracked.
  if git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
    if git ls-files --error-unmatch "$src" >/dev/null 2>&1; then
      run "git mv \"$src\" \"$dst\""
      return 0
    fi
  fi

  run "mv \"$src\" \"$dst\""
}

remove_empty_dir() {
  local dir="$1"
  if [[ -d "$dir" ]]; then
    if [[ -z "$(find "$dir" -mindepth 1 -print -quit 2>/dev/null)" ]]; then
      run "rmdir \"$dir\""
    fi
  fi
}

say "Reorganizing documentation under $REPO_ROOT"
say "DRY_RUN=$DRY_RUN"

# -------------------------------------------------------------------
# Create target directory structure
# -------------------------------------------------------------------

ensure_dir "docs/dev/requirements"
ensure_dir "docs/dev/architecture"
ensure_dir "docs/dev/adr"
ensure_dir "docs/dev/deployment"
ensure_dir "docs/dev/reference"
ensure_dir "docs/dev/setup"
ensure_dir "docs/dev/testing"

ensure_dir "docs/ai/context"
ensure_dir "docs/ai/prompts"
ensure_dir "docs/ai/tasks"
ensure_dir "docs/ai/plans"
ensure_dir "docs/ai/handoff"
ensure_dir "docs/ai/progress"
ensure_dir "docs/ai/rules"
ensure_dir "docs/ai/tutorial"

# -------------------------------------------------------------------
# Move current canonical docs into docs/dev/
# -------------------------------------------------------------------

# docs/requirements -> docs/dev/requirements
if [[ -d "docs/requirements" ]]; then
  while IFS= read -r -d '' file; do
    rel="${file#docs/requirements/}"
    move_file "$file" "docs/dev/requirements/$rel"
  done < <(find "docs/requirements" -type f -print0)
fi

# docs/architecture/adr -> docs/dev/adr
if [[ -d "docs/architecture/adr" ]]; then
  while IFS= read -r -d '' file; do
    rel="${file#docs/architecture/adr/}"
    move_file "$file" "docs/dev/adr/$rel"
  done < <(find "docs/architecture/adr" -type f -print0)
fi

# Remaining docs/architecture/*.md -> docs/dev/architecture/
if [[ -d "docs/architecture" ]]; then
  while IFS= read -r -d '' file; do
    # Skip files already handled from adr/
    if [[ "$file" == docs/architecture/adr/* ]]; then
      continue
    fi
    rel="${file#docs/architecture/}"
    move_file "$file" "docs/dev/architecture/$rel"
  done < <(find "docs/architecture" -maxdepth 1 -type f -name '*.md' -print0)
fi

# docs/deployment -> docs/dev/deployment
if [[ -d "docs/deployment" ]]; then
  while IFS= read -r -d '' file; do
    rel="${file#docs/deployment/}"
    move_file "$file" "docs/dev/deployment/$rel"
  done < <(find "docs/deployment" -type f -print0)
fi

# docs/reference -> docs/dev/reference
if [[ -d "docs/reference" ]]; then
  while IFS= read -r -d '' file; do
    rel="${file#docs/reference/}"
    move_file "$file" "docs/dev/reference/$rel"
  done < <(find "docs/reference" -type f -print0)
fi

# docs/setup -> docs/dev/setup
if [[ -d "docs/setup" ]]; then
  while IFS= read -r -d '' file; do
    rel="${file#docs/setup/}"
    move_file "$file" "docs/dev/setup/$rel"
  done < <(find "docs/setup" -type f -print0)
fi

# docs/testing -> docs/dev/testing
if [[ -d "docs/testing" ]]; then
  while IFS= read -r -d '' file; do
    rel="${file#docs/testing/}"
    move_file "$file" "docs/dev/testing/$rel"
  done < <(find "docs/testing" -type f -print0)
fi

# -------------------------------------------------------------------
# Move AI-operational docs into docs/ai/
# -------------------------------------------------------------------

# docs/tutorial
move_file "docs/tutorial/IDEMPOTENT_TUTORIAL.md" "docs/ai/tutorial/IDEMPOTENT_TUTORIAL.md"
move_file "docs/tutorial/MASTER_LOG.md" "docs/ai/progress/MASTER_LOG.md"

# Repo-root AI-ish files
move_file "Prompt-Design-1.md" "docs/ai/prompts/Prompt-Design-1.md"
move_file "README.aether.md" "docs/ai/context/README.aether.md"
move_file "tree.md" "docs/ai/context/tree.md"

# -------------------------------------------------------------------
# Clean up old empty directories if possible
# -------------------------------------------------------------------

remove_empty_dir "docs/requirements"
remove_empty_dir "docs/architecture/adr"
remove_empty_dir "docs/architecture"
remove_empty_dir "docs/deployment"
remove_empty_dir "docs/reference"
remove_empty_dir "docs/setup"
remove_empty_dir "docs/testing"
remove_empty_dir "docs/tutorial"

say "Done."
say
say "Next steps:"
say "1. Add/update:"
say "   - docs/README.md"
say "   - docs/dev/README.md"
say "   - docs/ai/README.md"
say "   - docs/DOCUMENTATION_GOVERNANCE.md"
say "2. Review git diff."
say "3. Commit the documentation reorganization."
