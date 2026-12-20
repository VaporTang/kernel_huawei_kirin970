#!/usr/bin/env bash
# Keep the historical entry point aligned with CI.
set -euo pipefail
cd "$(dirname "$0")"
exec bash ci/build-snow.sh
