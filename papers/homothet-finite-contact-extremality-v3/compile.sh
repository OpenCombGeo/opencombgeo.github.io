#!/bin/sh
# Ordinary Tectonic build from the manuscript source directory.
set -eu
cd "$(dirname "$0")"
export SOURCE_DATE_EPOCH=1798761600 FORCE_SOURCE_DATE=1
: "${XDG_CACHE_HOME:?Set XDG_CACHE_HOME to your normal writable Tectonic cache path}"
tectonic --bundle "$TECTONIC_BUNDLE" --only-cached --untrusted --keep-logs --keep-intermediates paper.tex
