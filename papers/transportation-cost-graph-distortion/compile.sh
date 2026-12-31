#!/bin/sh
set -eu
cd "$(dirname "$0")"
export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1
: "${XDG_CACHE_HOME:?Set XDG_CACHE_HOME to a writable cached Tectonic bundle}"
# Cache-only environments may need locally installed standard fonts.
copied=''
trap 'for f in $copied; do rm -f "$f"; done' EXIT HUP INT TERM
for source in /usr/share/texmf/fonts/type1/public/lm/lmri8.pfb /usr/share/texmf/fonts/tfm/public/lm/rm-lmr17.tfm /usr/share/texmf/fonts/tfm/public/lm/rm-lmr12.tfm /usr/share/texmf/fonts/tfm/public/lm/lmmi12.tfm /usr/share/texmf/fonts/tfm/public/lm/lmsy10.tfm /usr/share/texmf/fonts/type1/public/lm/lmr17.pfb /usr/share/texmf/fonts/type1/public/lm/lmmi12.pfb /usr/share/texlive/texmf-dist/fonts/type1/public/amsfonts/symbols/msam10.pfb /usr/share/texlive/texmf-dist/fonts/type1/public/amsfonts/symbols/msam7.pfb /usr/share/texmf/fonts/type1/public/lm/lmmib10.pfb /usr/share/texmf/fonts/type1/public/lm/lmr5.pfb /usr/share/texmf/fonts/type1/public/lm/lmr7.pfb /usr/share/texmf/fonts/tfm/public/lm/ec-lmr7.tfm /usr/share/texmf/fonts/tfm/public/lm/ec-lmr5.tfm /usr/share/texmf/fonts/type1/public/lm/lmbx8.pfb /usr/share/texmf/fonts/type1/public/lm/lmsy5.pfb; do
  name=${source##*/}
  if [ ! -e "$name" ] && [ -f "$source" ]; then
    cp "$source" "$name"
    copied="$copied $name"
  fi
done
tectonic --only-cached --untrusted --keep-logs --keep-intermediates paper.tex
