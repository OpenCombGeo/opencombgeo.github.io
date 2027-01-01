#!/bin/sh
set -eu
: "${TECTONIC_BUNDLE:?An explicit local Tectonic bundle is required}"
cd "$(dirname "$0")"
export SOURCE_DATE_EPOCH=1798761600 FORCE_SOURCE_DATE=1
tectonic --bundle "$TECTONIC_BUNDLE" --only-cached --untrusted --keep-logs --keep-intermediates paper.tex
