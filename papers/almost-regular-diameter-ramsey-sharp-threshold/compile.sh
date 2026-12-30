#!/bin/sh
# Ordinary Tectonic build with a caller-provided standard writable cache.
# Tectonic automatically reruns LaTeX until auxiliary files stabilize.
set -eu
export SOURCE_DATE_EPOCH=1798588800
export FORCE_SOURCE_DATE=1
: "${XDG_CACHE_HOME:?Set XDG_CACHE_HOME to your normal writable Tectonic cache path}"
tectonic --untrusted --keep-logs --keep-intermediates paper.tex
