#!/usr/bin/env bash
set -euo pipefail

REPO_NAME="ascii-and-shape-art"
GH_USER="mrxmrx-gsheu3"
DESC="Responsive ANSI Truecolor/mono ASCII terminal art, Python Turtle geometric spirals, and Image-to-ASCII CLI & web studio skill for AI agents."

git init -b main
git add .
git commit -m "Initial release: ascii-and-shape-art v1.0.0" || true

gh repo create "${GH_USER}/${REPO_NAME}" --public --description "$DESC" || true
git remote remove origin 2>/dev/null || true
git remote add origin "https://github.com/${GH_USER}/${REPO_NAME}.git"

git -c credential.helper='!f() { echo username='"${GH_USER}"'; echo password=$(gh auth token); }; f' push -u origin main --force

gh repo edit "${GH_USER}/${REPO_NAME}" \
  --description "$DESC" \
  --add-topic "ascii-art" \
  --add-topic "terminal-art" \
  --add-topic "python-turtle" \
  --add-topic "ansi-truecolor" \
  --add-topic "creative-coding" \
  --add-topic "termux" \
  --add-topic "image-to-ascii" \
  --add-topic "ai-skill" \
  --add-topic "generative-art"

echo "Published: https://github.com/${GH_USER}/${REPO_NAME}"
