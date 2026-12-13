#!/bin/sh
# Build all resumes. Run from the repo root inside the TeX Live image:
#   docker run --rm -v "$PWD:/work" -w /work texlive/texlive:latest sh tools/build.sh [public|private]
# public  (default, CI): no phone number.        Output: out/public/
# private (local only):  reads git-ignored private/phone.tex. Output: out/private/
set -eu
MODE=${1:-public}
case "$MODE" in public|private) ;; *) echo "usage: build.sh [public|private]" >&2; exit 2 ;; esac
OUT="out/$MODE"
mkdir -p "$OUT"
export TEXINPUTS=".:./src//:./public//:"

python3 tools/build_bank.py

PRETEX=""
if [ "$MODE" = private ]; then
  [ -f private/phone.tex ] || { echo "private/phone.tex missing (see private.example.tex)" >&2; exit 1; }
  PRETEX='\def\UsePrivate{}'
fi

for f in master.tex variants/ml.tex variants/sde.tex variants/security.tex variants/iiitv.tex; do
  echo "== $f"
  latexmk -pdf -interaction=nonstopmode -halt-on-error -silent \
    -outdir="$OUT" -usepretex="$PRETEX" "$f" >/dev/null || {
      echo "LaTeX failed on $f; log tail:" >&2; tail -n 40 "$OUT/$(basename "$f" .tex).log" >&2; exit 1; }
done

# Checks: every variant exactly 1 page; report overfull boxes.
status=0
for v in ml sde security iiitv; do
  pages=$(sed -n 's/^RESUME-PAGES: \([0-9]*\)$/\1/p' "$OUT/$v.log" | tail -n 1)
  echo "$v: ${pages:-?} page(s)"
  if [ "$pages" != 1 ]; then echo "ERROR: $v.tex must be exactly 1 page" >&2; status=1; fi
done
for v in master ml sde security; do
  n=$(grep -c '^Overfull \\hbox' "$OUT/$v.log" || true)
  [ "$n" = 0 ] || echo "WARNING: $v has $n overfull line(s): $(grep -A1 '^Overfull \\hbox' "$OUT/$v.log" | head -n 6 | tr '\n' ' ')"
done
master_pages=$(sed -n 's/^RESUME-PAGES: \([0-9]*\)$/\1/p' "$OUT/master.log" | tail -n 1)
echo "master: $master_pages page(s)"
exit $status
