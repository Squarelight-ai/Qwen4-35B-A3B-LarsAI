#!/usr/bin/env bash
# Launch an OpenAI-compatible llama.cpp server for Qwen4-35B-A3B-LarsAI.
# Pulls directly from Hugging Face (`squarelight/Qwen4-35B-A3B-LarsAI`).
#
# Usage:
#   ./scripts/serve_llama.sh              # default: UD-Q6_K on port 8080
#   QUANT=UD-Q4_K_XL PORT=8081 ./scripts/serve_llama.sh

set -euo pipefail

REPO="${HF_REPO:-squarelight/Qwen4-35B-A3B-LarsAI}"
QUANT="${QUANT:-UD-Q6_K}"
PORT="${PORT:-8080}"
CTX="${CTX:-16384}"
NGL="${NGL:-99}"

exec llama-server \
  -hf "${REPO}:${QUANT}" \
  --alias "Qwen4-35B-A3B-LarsAI" \
  -c "${CTX}" \
  -ngl "${NGL}" \
  --flash-attn on \
  --jinja \
  --reasoning off \
  --port "${PORT}" \
  --spec-type draft-mtp \
  --spec-draft-n-max 3
