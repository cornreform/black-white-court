#!/usr/bin/env bash
# 黑白法庭 — Universal Installer
# One-liner: curl -fsSL https://raw.githubusercontent.com/cornreform/black-white-court/main/install.sh | bash
#
# Self-detects the host platform and installs the court protocol accordingly.
# Supported: hermes, baw, openclow, cli-only

set -euo pipefail

REPO="https://github.com/cornreform/black-white-court"
TMP_DIR=$(mktemp -d)
trap 'rm -rf "$TMP_DIR"' EXIT

echo "⚖️ 黑白法庭 — Universal Installer"

# Detect platform
detect_platform() {
  # 1. Hermes Agent
  if command -v hermes &>/dev/null && [ -d "$HOME/.hermes" ]; then
    echo "hermes"
    return
  fi
  # 2. BAW Agent
  if command -v baw &>/dev/null || [ -d "$HOME/BAW" ] || [ -d "$HOME/baw" ] || [ -f "$HOME/.baw/config.yaml" ]; then
    echo "baw"
    return
  fi
  # 3. OpenClow (placeholder detection)
  if command -v openclow &>/dev/null || [ -d "$HOME/.openclow" ]; then
    echo "openclow"
    return
  fi
  # 4. Generic / CLI-only
  echo "generic"
}

PLATFORM=$(detect_platform)
echo "🔍 Detected platform: $PLATFORM"

# Clone repo (shallow)
git clone --depth 1 "$REPO.git" "$TMP_DIR/black-white-court" 2>/dev/null || {
  echo "❌ Failed to clone repo"
  exit 1
}

install_hermes() {
  SKILL_DIR="$HOME/.hermes/profiles/sticky/skills/court-core"
  mkdir -p "$SKILL_DIR"
  cp "$TMP_DIR/black-white-court/adapters/hermes/SKILL.md" "$SKILL_DIR/"
  cp "$TMP_DIR/black-white-court/protocol/"*.md "$SKILL_DIR/"
  cp "$TMP_DIR/black-white-court/prompts/"*.md "$SKILL_DIR/"
  echo "✅ Installed as Hermes skill: court-core"
  echo "   Use: skill_view('court-core') to activate"
}

install_baw() {
  TARGET="$HOME/BAW"
  [ ! -d "$TARGET" ] && TARGET="$HOME/baw"
  mkdir -p "$TARGET/core" "$TARGET/prompts"
  # Install court module
  cat > "$TARGET/core/adversarial.py" << 'PYEOF'
"""
黑白法庭 — BAW Adversarial Court Protocol
Import from: from core.adversarial import AdversarialCourt, DevilVoice, AngelVoice
"""
import re, logging
from typing import Optional

DEVIL_SYSTEM_PROMPT = """You are BAW's DEVIL — the independent critic..."""
ANGEL_SYSTEM_PROMPT = """You are BAW's ANGEL — the independent advocate..."""

class DevilVoice:
    def __init__(self, model, angel_persona: str, config=None):
        self.model = model
        self.config = config or {}
        self.system_prompt = DEVIL_SYSTEM_PROMPT.format(angel_persona=angel_persona)
    # ... (see full source in repo)

class AngelVoice:
    # ... (see full source in repo)

class AdversarialCourt:
    # ... (see full source in repo)
PYEOF
  cp "$TMP_DIR/black-white-court/prompts/"*.md "$TARGET/prompts/"
  echo "✅ Installed for BAW"
  echo "   Add to SOUL.md: 'BAW supports 黑白法庭 adversarial court mode'"
}

install_generic() {
  DEST="$HOME/.black-white-court"
  mkdir -p "$DEST"
  cp -r "$TMP_DIR/black-white-court/"* "$DEST/"
  chmod +x "$DEST/adapters/cli/court.py"
  ln -sf "$DEST/adapters/cli/court.py" "$HOME/.local/bin/court" 2>/dev/null || true
  echo "✅ Installed to $DEST"
  echo "   CLI: court --prompt \"Your question\" --language zh"
}

case "$PLATFORM" in
  hermes) install_hermes ;;
  baw)    install_baw ;;
  openclow) echo "⚠️ OpenClow adapter coming soon — installing CLI only" ; install_generic ;;
  *)      install_generic ;;
esac

echo ""
echo "⚖️  黑白法庭 v0.1.0 安裝完成"
echo "   Docs: $REPO"
