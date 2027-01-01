#!/bin/sh
set -eu
cd "$(dirname "$0")"
export SOURCE_DATE_EPOCH=1798796848 FORCE_SOURCE_DATE=1
set -- --keep-logs --keep-intermediates paper.tex
if [ -n "${TECTONIC_BUNDLE:-}" ]; then
    set -- -b "$TECTONIC_BUNDLE" "$@"
fi
tectonic -X compile "$@"
