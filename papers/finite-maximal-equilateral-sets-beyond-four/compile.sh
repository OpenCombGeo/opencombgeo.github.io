#!/bin/sh
set -eu
cd "$(dirname "$0")"
export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1
if [ -n "${TECTONIC_BUNDLE:-}" ]; then
    tectonic --bundle "$TECTONIC_BUNDLE" --only-cached --untrusted --keep-intermediates paper.tex
else
    tectonic --only-cached --untrusted --keep-intermediates paper.tex
fi
