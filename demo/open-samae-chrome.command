#!/bin/bash
# Ouvre la fenêtre Chrome de démo Samae AI (profil dédié, déjà connecté).
# Le code d'accès reste SAMAE2026 si la session a expiré.
open -na "Google Chrome" --args \
  --user-data-dir="$HOME/.config/samae-ai-chrome-demo" \
  --no-first-run --no-default-browser-check --window-size=1440,900 \
  "https://samae-ai-production.up.railway.app/"
