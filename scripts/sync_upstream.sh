#!/usr/bin/env bash
# Non-destructive Live Upstream GitHub Sync helper for grok-bot-gamer (Protocol 15)
# Usage:
#   bash scripts/sync_upstream.sh --init  [--dir gaming-reference/grok-bot-gamer]
#   bash scripts/sync_upstream.sh --check [--dir gaming-reference/grok-bot-gamer]
#   bash scripts/sync_upstream.sh --apply [--dir gaming-reference/grok-bot-gamer]
#
# Exit codes:
#   0 = Up to date (or successfully initialized / synced)
#   2 = Updates available (in --check mode)
#   1 = Error (missing git, non-fast-forward divergence, invalid directory, etc.)
set -euo pipefail

MODE="check"
REF_DIR="gaming-reference/grok-bot-gamer"
REPO_URL="https://github.com/smallsteps-works/grok-bot-gamer.git"
BRANCH="main"
QUIET=0

usage() {
  cat <<'EOF'
Usage: sync_upstream.sh [--init | --check | --apply] [options]

Modes:
  --init             Clone the read-only reference repository if not present
  --check            Fetch upstream without modifying files (exit 0=current, 2=updates available)
  --apply            Fast-forward pull (--ff-only) and print SHA-256 + category diff report

Options:
  --dir <path>       Reference clone directory (default: gaming-reference/grok-bot-gamer)
  --repo <url>       Upstream Git URL (default: https://github.com/smallsteps-works/grok-bot-gamer.git)
  --branch <name>    Upstream branch (default: main)
  --quiet            Suppress output when already up to date
  -h, --help         Show this help text
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --init)   MODE="init"; shift ;;
    --check)  MODE="check"; shift ;;
    --apply)  MODE="apply"; shift ;;
    --dir)    REF_DIR="${2:-}"; shift 2 ;;
    --repo)   REPO_URL="${2:-}"; shift 2 ;;
    --branch) BRANCH="${2:-}"; shift 2 ;;
    --quiet)  QUIET=1; shift ;;
    -h|--help) usage; exit 0 ;;
    *)
      echo "ERROR: Unknown argument: $1" >&2
      usage >&2
      exit 1
      ;;
  esac
done

if ! command -v git >/dev/null 2>&1; then
  echo "ERROR: git is required for sync_upstream.sh" >&2
  exit 1
fi

hash_file() {
  local target="$1"
  if [[ ! -f "$target" ]]; then
    echo "MISSING"
    return
  fi
  if command -v sha256sum >/dev/null 2>&1; then
    sha256sum "$target" | awk '{print $1}'
  elif command -v shasum >/dev/null 2>&1; then
    shasum -a 256 "$target" | awk '{print $1}'
  else
    echo "NO_SHA256_TOOL"
  fi
}

categorize_file() {
  local f="$1"
  case "$f" in
    GAMING_BOT_OPERATING_MANUAL.md|UPGRADE_PATCH_DROP_IN.md|skills/*)
      echo "PROTOCOL_CORE"
      ;;
    scripts/*|engines/*/templates/*)
      echo "TEMPLATES_OR_SCRIPTS"
      ;;
    ontology.json|ontology/shards/*)
      echo "ONTOLOGY"
      ;;
    *)
      echo "ADDITIVE_DOCS"
      ;;
  esac
}

if [[ "$MODE" == "init" ]]; then
  if [[ -d "$REF_DIR/.git" ]]; then
    [[ "$QUIET" -eq 0 ]] && echo "Reference clone already exists at $REF_DIR"
    exit 0
  fi
  mkdir -p "$(dirname "$REF_DIR")"
  git clone --branch "$BRANCH" --single-branch "$REPO_URL" "$REF_DIR"
  HEAD_SHA="$(git -C "$REF_DIR" rev-parse --short HEAD)"
  ONTO_HASH="$(hash_file "$REF_DIR/ontology.json")"
  echo "INITIALIZED: $REF_DIR @ $HEAD_SHA (ontology.json sha256: $ONTO_HASH)"
  exit 0
fi

if [[ ! -d "$REF_DIR/.git" ]]; then
  echo "ERROR: Reference clone not found at $REF_DIR. Run with --init first." >&2
  exit 1
fi

# Ensure reference clone has no local edits before syncing
if [[ -n "$(git -C "$REF_DIR" status --porcelain)" ]]; then
  echo "ERROR: Reference clone $REF_DIR has local modifications; refusing to overwrite." >&2
  exit 1
fi

git -C "$REF_DIR" fetch --quiet origin "$BRANCH"

LOCAL_SHA="$(git -C "$REF_DIR" rev-parse HEAD)"
REMOTE_SHA="$(git -C "$REF_DIR" rev-parse "origin/$BRANCH")"

if [[ "$LOCAL_SHA" == "$REMOTE_SHA" ]]; then
  if [[ "$QUIET" -eq 0 ]]; then
    echo "UP_TO_DATE: $REF_DIR @ $(git -C "$REF_DIR" rev-parse --short HEAD)"
  fi
  exit 0
fi

BEHIND_COUNT="$(git -C "$REF_DIR" rev-list --count "${LOCAL_SHA}..${REMOTE_SHA}")"
CHANGED_FILES="$(git -C "$REF_DIR" diff --name-only "${LOCAL_SHA}..${REMOTE_SHA}")"

HAS_PROTOCOL_CORE=0
HAS_SCRIPTS=0
HAS_ONTOLOGY=0

while IFS= read -r f; do
  [[ -z "$f" ]] && continue
  cat_name="$(categorize_file "$f")"
  case "$cat_name" in
    PROTOCOL_CORE)        HAS_PROTOCOL_CORE=1 ;;
    TEMPLATES_OR_SCRIPTS) HAS_SCRIPTS=1 ;;
    ONTOLOGY)             HAS_ONTOLOGY=1 ;;
  esac
done <<< "$CHANGED_FILES"

if [[ "$MODE" == "check" ]]; then
  echo "UPDATES_AVAILABLE: $BEHIND_COUNT commit(s) behind origin/$BRANCH"
  echo "Commits:"
  git -C "$REF_DIR" log --oneline "${LOCAL_SHA}..${REMOTE_SHA}"
  echo "Changed files (with safety category):"
  while IFS= read -r f; do
    [[ -z "$f" ]] && continue
    printf "  [%s] %s\n" "$(categorize_file "$f")" "$f"
  done <<< "$CHANGED_FILES"
  [[ "$HAS_SCRIPTS" -eq 1 ]] && echo "REVIEW_REQUIRED: Executable scripts or templates changed; inspect diff before running."
  [[ "$HAS_PROTOCOL_CORE" -eq 1 ]] && echo "ASK_FIRST_CHECK: Core protocol files changed; check for breaking workflow changes."
  exit 2
fi

# --apply mode: capture before-hashes, fast-forward pull, print diff report
BEFORE_ONTO_HASH="$(hash_file "$REF_DIR/ontology.json")"

git -C "$REF_DIR" pull --ff-only origin "$BRANCH"

AFTER_SHA="$(git -C "$REF_DIR" rev-parse --short HEAD)"
AFTER_ONTO_HASH="$(hash_file "$REF_DIR/ontology.json")"

echo "SYNCED: $REF_DIR updated by $BEHIND_COUNT commit(s) -> $AFTER_SHA"
echo "Commits applied:"
git -C "$REF_DIR" log --oneline "${LOCAL_SHA}..HEAD"
echo "Changed files (with SHA-256 and safety category):"
while IFS= read -r f; do
  [[ -z "$f" ]] && continue
  printf "  [%s] %s (sha256: %s)\n" "$(categorize_file "$f")" "$f" "$(hash_file "$REF_DIR/$f")"
done <<< "$CHANGED_FILES"

if [[ "$HAS_ONTOLOGY" -eq 1 ]]; then
  echo "ONTOLOGY_UPDATED: $BEFORE_ONTO_HASH -> $AFTER_ONTO_HASH"
fi
if [[ "$HAS_SCRIPTS" -eq 1 ]]; then
  echo "ACTION_REVIEW_SCRIPTS: Templates or scripts changed. Inspect git diff ${LOCAL_SHA}..HEAD before running updated scripts."
fi
if [[ "$HAS_PROTOCOL_CORE" -eq 1 ]]; then
  echo "ACTION_CHECK_BREAKING: Core protocol docs changed. Ask the owner before altering existing workflow preferences."
fi
exit 0
