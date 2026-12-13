#!/usr/bin/env bash
# Repository verification entry point, used locally and in CI.
# Read-only: it never rewrites source files.
# Usage: bash scripts/check.sh
set -euo pipefail

cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." >/dev/null

export PYTHONDONTWRITEBYTECODE=1
# The default gate always verifies reference solutions, never practice tasks.
unset PYM_PRACTICE

python3 -c 'import sys; sys.exit(sys.version_info < (3, 12))' || {
    echo "Python 3.12 is required; found: $(python3 --version)" >&2
    exit 1
}
python3 --version

printf '\n==> Repository structure, syntax and source conventions\n'
python3 -m scripts.verify_repository

printf '\n==> unittest discovery\n'
python3 -m unittest discover -v

printf '\nAll checks passed.\n'
