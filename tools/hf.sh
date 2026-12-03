#!/bin/bash
# HyperFrames CLI wrapper for this host: pinned version + headless browser path.
export HYPERFRAMES_BROWSER_PATH=/home/ubuntu/.cache/ms-playwright/chromium_headless_shell-1228/chrome-linux/headless_shell
export HYPERFRAMES_NO_UPDATE_CHECK=1
cd "$(dirname "$0")/.." || exit 1
exec npx --yes hyperframes@0.9.15 "$@"
