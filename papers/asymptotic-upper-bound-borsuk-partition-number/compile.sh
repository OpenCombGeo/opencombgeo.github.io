#!/bin/sh
set -eu
cd "$(dirname "$0")"
export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1
: "${XDG_CACHE_HOME:?Set XDG_CACHE_HOME to a writable cached Tectonic bundle}"
test ! -e main.tex
cp paper.tex main.tex
copied=''
trap 'rm -f main.tex; for f in $copied; do rm -f "$f"; done' EXIT HUP INT TERM
for source in /usr/share/texlive/texmf-dist/fonts/type1/public/amsfonts/symbols/msam10.pfb /usr/share/texmf/fonts/type1/public/lm/lmmib10.pfb /usr/share/texmf/fonts/type1/public/lm/lmr5.pfb; do
  name=${source##*/}
  if [ ! -e "$name" ] && [ -f "$source" ]; then
    cp "$source" "$name"
    copied="$copied $name"
  fi
done
tectonic --only-cached --untrusted --keep-logs --keep-intermediates main.tex
mv main.pdf paper.pdf
mv main.aux paper.aux
[ ! -f main.log ] || mv main.log paper.log
[ ! -f main.out ] || mv main.out paper.out
