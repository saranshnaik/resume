# resume

LaTeX resumes for Saransh Naik: one bullet bank, one master, three one-page variants,
compiled by GitHub Actions in the official TeX Live Docker image and published to GitHub Pages.

| Live page | PDF |
|---|---|
| [ML / AI](https://saranshnaik.github.io/resume/ml/) | [PDF](https://saranshnaik.github.io/resume/pdf/Saransh_Naik_Resume_ML.pdf) |
| [Software Engineering](https://saranshnaik.github.io/resume/sde/) | [PDF](https://saranshnaik.github.io/resume/pdf/Saransh_Naik_Resume_SDE.pdf) |
| [Security & Privacy](https://saranshnaik.github.io/resume/security/) | [PDF](https://saranshnaik.github.io/resume/pdf/Saransh_Naik_Resume_Security.pdf) |
| [Institute format (IIIT Vadodara)](https://saranshnaik.github.io/resume/iiitv/) | [PDF](https://saranshnaik.github.io/resume/pdf/Saransh_Naik_Resume_IIITV.pdf) |

## How it fits together

```
bullets.md ──tools/build_bank.py──► src/generated/bank.tex (macros, git-ignored)
                                           │
src/resume.sty + src/education.tex ────────┤
                                           ▼
master.tex, variants/{ml,sde,security}.tex  ──latexmk──►  out/public/*.pdf
                                                               │
site/ templates ──tools/build_site.py (gs renders PNGs)──►  _site/ ──► GitHub Pages
```

- **`bullets.md`** is the single source of truth. Each entry has an ID and metadata; each bullet has an ID and tags (`ml`, `sde`, `sec`, `master`, `hold`).
- **Resumes contain no bullet text.** They pick entries and bullets by ID: `\Item{mis}{mis-engine, mis-bench}`.
- **Master** (`master.tex`) has everything public in the bank. It is built (to catch errors) but never published or uploaded; local builds add private sections from `private/`.
- **Variants** must be exactly one page; the build fails otherwise.
- **`variants/iiitv.tex`** uses the institute's fixed template (preamble unchanged) for SDE + AI/ML roles. A small hook after the preamble loads the bank; bullets use `iiitv`-tagged IDs. The logo is `public/institute_logo.png`.

## Build locally (Docker)

```sh
docker run --rm -v "$PWD:/work" -w /work texlive/texlive:latest sh tools/build.sh public
docker run --rm -v "$PWD:/work" -w /work texlive/texlive:latest python3 tools/build_site.py
```

PDFs land in `out/public/`, the site in `_site/` (open `_site/index.html`).

### Private build (with phone number)

The phone number is never committed. Copy `private.example.tex` to `private/phone.tex` (`private/` is git-ignored), fill it in, then:

```sh
docker run --rm -v "$PWD:/work" -w /work texlive/texlive:latest sh tools/build.sh private
```

Output: `out/private/` (use these for direct applications).

## Edit workflow

1. Change or add a bullet in `bullets.md` (keep the format described at its top).
2. Reference its ID in the variant(s).
3. Build locally or just push; CI compiles, checks page counts and redeploys the pages.

## CI

`.github/workflows/build.yml`: on push to `main` (and on PRs, build only) it runs `tools/build.sh public`
and `tools/build_site.py` in `texlive/texlive:latest`, uploads the 3 variant PDFs as a run artifact and deploys `_site/` to Pages.
One-time setup: **Settings → Pages → Source: GitHub Actions**.

## Private folder (local only, git-ignored)

| File | Purpose |
|---|---|
| `private/phone.tex` | phone number, used by `build.sh private` |
| `private/bullets.md` | private bank entries (same format), merged into local builds |
| `private/master-extra.tex` | extra master sections (e.g. HOLD), added by `master.tex` if present |
| `private/notes.md` | internal notes and open questions |
