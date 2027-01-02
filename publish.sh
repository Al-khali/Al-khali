#!/usr/bin/env bash
# Publie README.md et les images qu'il affiche sur le dépôt du profil.
set -euo pipefail

PUBLIC="${PUBLIC_REMOTE:-git@github.com:Al-khali/Al-khali.git}"
root="$(cd "$(dirname "$0")" && pwd)"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT

cd "$root"
# README.md + uniquement les images qu'il affiche
cp --parents README.md $(grep -oE '\./[^"]+\.svg' README.md | sort -u) "$tmp/"
cd "$tmp"
git init -q -b main

# Garde-fou : la cible n'a jamais plus d'un commit. Sinon ce n'est pas le bon dépôt
# (après un renommage, GitHub redirige l'ancien nom) et on refuse de l'écraser.
heads="$(git ls-remote --heads "$PUBLIC" main)"
if [ -n "$heads" ]; then
  git fetch -q --depth 2 "$PUBLIC" main
  if [ "$(git rev-list --count FETCH_HEAD)" -gt 1 ]; then
    echo "Refus : la cible a plus d'un commit, ce n'est pas le bon dépôt." >&2
    exit 1
  fi
fi

git add -A
git -c user.name="github-actions[bot]" \
    -c user.email="41898282+github-actions[bot]@users.noreply.github.com" \
    -c commit.gpgsign=false \
    commit -q -m "readme"
git push -q --force "$PUBLIC" main
echo "Publié."
