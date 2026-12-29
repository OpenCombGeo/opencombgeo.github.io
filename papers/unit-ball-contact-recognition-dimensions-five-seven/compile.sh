#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
C="${OCG_TEX_COMPILER:-$(pwd)}"
export TEXFORMATS="$C:"
export TEXINPUTS=".:/usr/share/texlive/texmf-dist/tex//:/usr/share/texmf/tex//:"
export TFMFONTS="/usr/share/texlive/texmf-dist/fonts/tfm//:/usr/share/texmf/fonts/tfm//:"
export VFFONTS="/usr/share/texlive/texmf-dist/fonts/vf//:/usr/share/texmf/fonts/vf//:"
export T1FONTS="/usr/share/texlive/texmf-dist/fonts/type1//:/usr/share/texmf/fonts/type1//:/usr/share/fonts/X11/Type1//:"
export ENCFONTS="/usr/share/texlive/texmf-dist/fonts/enc//:/usr/share/texmf/fonts/enc//:"
export TEXFONTMAPS="$C:/usr/share/texlive/texmf-dist/fonts/map//:/usr/share/texmf/fonts/map//:"
export SOURCE_DATE_EPOCH=1798502400 FORCE_SOURCE_DATE=1
pdflatex -halt-on-error -interaction=nonstopmode paper.tex >build-pass1.txt
pdflatex -halt-on-error -interaction=nonstopmode paper.tex >build-pass2.txt
pdflatex -halt-on-error -interaction=nonstopmode paper.tex >build-pass3.txt
pdflatex -halt-on-error -interaction=nonstopmode paper.tex >build-pass4.txt
