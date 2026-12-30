#!/bin/sh
set -eu
cd "$(dirname "$0")"
# Requires an already functioning ordinary Tectonic installation.
# No cache redirection, setup, network workaround or privilege change is performed here.
SOURCE_DATE_EPOCH=1798502400 tectonic --untrusted --keep-logs --keep-intermediates paper.tex
