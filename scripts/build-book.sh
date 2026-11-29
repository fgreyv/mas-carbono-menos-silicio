#!/usr/bin/env bash
# Genera el libro en EPUB y PDF a partir de docs/ con Pandoc.
# Uso: scripts/build-book.sh [epub|pdf|all] [es|en] [outdir]
# Requisitos: pandoc >= 3, python3 con PyYAML; para PDF, WeasyPrint.
set -euo pipefail
cd "$(dirname "$0")/.."
TARGET="all"
LANG_CODE="es"
OUT_DIR=""
for arg in "$@"; do
  case "$arg" in
    epub|pdf|all) TARGET="$arg" ;;
    es|en) LANG_CODE="$arg" ;;
    *) OUT_DIR="$arg" ;;
  esac
done
if [[ -z "$OUT_DIR" ]]; then
  OUT_DIR="dist"
fi
WORK="_book"
NAME="mas-carbono-menos-silicio"
META="book/metadata.yaml"
PREPARE=(python3 scripts/prepare_book.py)
if [[ "$LANG_CODE" == "en" ]]; then
  WORK="_book-en"
  NAME="more-carbon-less-silicon"
  META="book/metadata-en.yaml"
  PREPARE=(python3 scripts/prepare_book.py --lang en)
fi
VERSION="${VERSION:-$(git describe --tags --always 2>/dev/null || echo dev)}"
rm -rf "$WORK" && mkdir -p "$OUT_DIR"
mapfile -t CHAPTERS < <("${PREPARE[@]}" "$WORK")

COMMON=(--from=markdown+autolink_bare_uris+raw_html-implicit_header_references
        --metadata-file="$META" --resource-path=.:docs
        --toc --toc-depth=2 --metadata=version:"$VERSION")

if [[ "$TARGET" == "epub" || "$TARGET" == "all" ]]; then
  pandoc "${COMMON[@]}" --to=epub3 --split-level=1 --css=book/epub.css \
    --epub-cover-image=docs/assets/img/portada.png \
    -o "$OUT_DIR/$NAME.epub" "${CHAPTERS[@]}"
  echo "EPUB: $OUT_DIR/$NAME.epub"
fi
if [[ "$TARGET" == "pdf" || "$TARGET" == "all" ]]; then
  pandoc "${COMMON[@]}" --to=html5 --standalone --embed-resources --css=book/pdf.css \
    --include-before-body=book/pdf-cover.html --pdf-engine=weasyprint -o "$OUT_DIR/$NAME.pdf" "${CHAPTERS[@]}"
  echo "PDF:  $OUT_DIR/$NAME.pdf"
fi
