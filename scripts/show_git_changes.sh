#!/bin/sh
# Read-only inspection of local modifications and committed branch differences.
set -eu
ROOT=$(git rev-parse --show-toplevel)
cd "$ROOT"
printf '%s\n' '--- Current branch ---'
git branch --show-current
printf '%s\n' '--- Working tree (all untracked files) ---'
git status --short --untracked-files=all
printf '%s\n' '--- Unstaged changes ---'
git diff --stat
printf '%s\n' '--- Staged changes ---'
git diff --cached --stat
if git show-ref --verify --quiet refs/remotes/origin/main; then
  printf '%s\n' '--- Feature branch differences from origin/main ---'
  git diff origin/main...HEAD --name-status
  printf '%s\n' '--- Commits ahead of origin/main ---'
  git log --oneline origin/main..HEAD
else
  printf '%s\n' 'origin/main is unavailable; skipping remote comparison.'
fi
printf '%s\n' 'Read-only inspection completed. Nothing staged, committed or pushed.'
