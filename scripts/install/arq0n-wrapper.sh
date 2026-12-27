#!/usr/bin/env bash
# arq0n-wrapper.sh — symlinked to ~/.local/bin/arq0n.
# Activates the managed venv and execs the real arq0n CLI.

ARQ0N_HOME="${ARQ0N_HOME:-$HOME/.arq0n}"
VENV="$ARQ0N_HOME/.venv"

if [[ ! -d "$VENV" ]]; then
    echo "arq0n: venv not found at $VENV" >&2
    echo "Re-run the installer: curl -fsSL https://ar0x1.github.io/ARQ0N/install.sh | bash" >&2
    exit 1
fi

exec "$VENV/bin/arq0n" "$@"
