#!/bin/sh
set -eu
cd "$(dirname "$0")"
export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1
set -- --only-cached --untrusted --keep-logs --keep-intermediates paper.tex
if [ -n "${TECTONIC_BUNDLE:-}" ]; then
    set -- --bundle "$TECTONIC_BUNDLE" "$@"
fi
tectonic "$@"
