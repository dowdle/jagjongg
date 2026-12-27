#!/bin/sh
# preview.sh DIR: small pictures of all pages of both PDFs
set -e
mkdir -p "$1"; cd "$(dirname "$0")/../release"
pdftoppm -r 80 -png jagjongg-instructions.pdf "$1/i"; pdftoppm -r 95 -png jagjongg-manual.pdf "$1/m"
cd "$1"; magick montage i-*.png -tile 3x -geometry +5+5 gi.png
magick montage $(ls m-*.png | head -10) -tile 5x -geometry 390x+4+4 gm1.png; magick montage $(ls m-*.png | tail -10) -tile 5x -geometry 390x+4+4 gm2.png
