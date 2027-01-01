#!/bin/sh
set -eu
: "${TECTONIC_BUNDLE:?An explicit local Tectonic bundle is required}"
cd "$(dirname "$0")"
export SOURCE_DATE_EPOCH=1798761600 FORCE_SOURCE_DATE=1
set -- --only-cached --untrusted --keep-logs --keep-intermediates paper.tex
if [ -n "${TECTONIC_BUNDLE:-}" ]; then
    set -- --bundle "$TECTONIC_BUNDLE" "$@"
fi
tectonic "$@"
# Second invocation resolves cross-reference destinations for a byte-identical fresh build.
tectonic "$@"
