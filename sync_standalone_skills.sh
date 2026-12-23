#!/usr/bin/env bash
set -euo pipefail

# ==============================================================================
# Sync skill folders between glitterpixely/skills and the 6 standalone repos
# using your local SSH key (no PAT required).
#
# Usage:
#   ./sync_standalone_skills.sh pull [skill] [--commit]
#   ./sync_standalone_skills.sh push [skill]
# ==============================================================================

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ALL_SKILLS=(
  h3-prompt-writing
  kling-45-prompting
  kling-image-4-prompting
  minimax-music-30
  seedance-25
  suno-song-builder
)

MODE="${1:-}"
shift || true

COMMIT_AFTER_PULL=false
TARGET_SKILLS=()
for arg in "$@"; do
  case "$arg" in
    --commit)
      COMMIT_AFTER_PULL=true
      ;;
    *)
      TARGET_SKILLS+=("$arg")
      ;;
  esac
done

if [ "${#TARGET_SKILLS[@]}" -eq 0 ]; then
  TARGET_SKILLS=("${ALL_SKILLS[@]}")
fi

if [ "$MODE" != "pull" ] && [ "$MODE" != "push" ]; then
  echo "Usage: $0 <pull|push> [skill-name ...] [--commit]" >&2
  exit 1
fi

TMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TMP_DIR"' EXIT

if [ "$MODE" = "pull" ]; then
  UPDATED=()
  for SKILL in "${TARGET_SKILLS[@]}"; do
    CLONE_DIR="${TMP_DIR}/${SKILL}"
    echo "[pull] Fetching glitterpixely/${SKILL}..."
    git clone --depth=1 --branch main "git@github.com:glitterpixely/${SKILL}.git" "$CLONE_DIR" >/dev/null 2>&1
    mkdir -p "${REPO_ROOT}/${SKILL}"
    rsync -a --delete \
      --exclude='.git' \
      --exclude='.github' \
      --exclude='README.md' \
      --exclude='LICENSE' \
      --exclude='.DS_Store' \
      --exclude='__pycache__' \
      "${CLONE_DIR}/" "${REPO_ROOT}/${SKILL}/"

    if [ -n "$(git -C "$REPO_ROOT" status --porcelain -- "$SKILL")" ]; then
      UPDATED+=("$SKILL")
      echo "  -> Updated ${SKILL} in glitterpixely/skills"
    else
      echo "  -> Already in sync"
    fi
  done

  if [ "${#UPDATED[@]}" -gt 0 ] && [ "$COMMIT_AFTER_PULL" = true ]; then
    git -C "$REPO_ROOT" add -- "${UPDATED[@]}"
    JOINED="$(IFS=', '; echo "${UPDATED[*]}")"
    git -C "$REPO_ROOT" commit -m "sync(skills): pull updates from ${JOINED}"
  fi
else
  for SKILL in "${TARGET_SKILLS[@]}"; do
    CLONE_DIR="${TMP_DIR}/${SKILL}"
    echo "[push] Syncing ${SKILL} -> glitterpixely/${SKILL}..."
    git clone --depth=1 --branch main "git@github.com:glitterpixely/${SKILL}.git" "$CLONE_DIR" >/dev/null 2>&1
    rsync -a --delete \
      --exclude='.git' \
      --exclude='.github' \
      --exclude='README.md' \
      --exclude='LICENSE' \
      --exclude='.DS_Store' \
      --exclude='__pycache__' \
      "${REPO_ROOT}/${SKILL}/" "${CLONE_DIR}/"

    if [ -n "$(git -C "$CLONE_DIR" status --porcelain)" ]; then
      SUBJECT="$(git -C "$REPO_ROOT" log -1 --format='%s' -- "$SKILL")"
      git -C "$CLONE_DIR" add -A
      git -C "$CLONE_DIR" commit -m "sync(${SKILL}): ${SUBJECT}"
      git -C "$CLONE_DIR" push origin main
      echo "  -> Pushed update to glitterpixely/${SKILL}"
    else
      echo "  -> Already in sync"
    fi
  done
fi
