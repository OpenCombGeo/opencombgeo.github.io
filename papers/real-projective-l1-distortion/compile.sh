#!/bin/sh
set -eu
cd "$(dirname "$0")"
export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1
: "${XDG_CACHE_HOME:?Set XDG_CACHE_HOME to a writable cached Tectonic bundle}"
# In a cache-only sandbox, use the standard installed Latin Modern font if its PFB is missing from the cache.
# This is an ordinary local package resource, not a document input; remove only our temporary copy.
if [ ! -e lmr5.pfb ] && [ -f /usr/share/texmf/fonts/type1/public/lm/lmr5.pfb ]; then
  cp /usr/share/texmf/fonts/type1/public/lm/lmr5.pfb lmr5.pfb
  trap 'rm -f lmr5.pfb' EXIT HUP INT TERM
fi
tectonic --only-cached --untrusted --keep-logs --keep-intermediates paper.tex
