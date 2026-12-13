# resume

My resumes as LaTeX. One file holds every bullet point (`bullets.md`); each resume picks the bullets it needs.
Every push to `main` rebuilds all PDFs and republishes the live pages.

| Resume | Live page | PDF |
|---|---|---|
| ML / AI | [/resume/ml/](https://saranshnaik.github.io/resume/ml/) | [PDF](https://saranshnaik.github.io/resume/pdf/Saransh_Naik_Resume_ML.pdf) |
| Software Engineering | [/resume/sde/](https://saranshnaik.github.io/resume/sde/) | [PDF](https://saranshnaik.github.io/resume/pdf/Saransh_Naik_Resume_SDE.pdf) |
| Security & Privacy | [/resume/security/](https://saranshnaik.github.io/resume/security/) | [PDF](https://saranshnaik.github.io/resume/pdf/Saransh_Naik_Resume_Security.pdf) |
| Institute format (IIIT Vadodara) | [/resume/iiitv/](https://saranshnaik.github.io/resume/iiitv/) | [PDF](https://saranshnaik.github.io/resume/pdf/Saransh_Naik_Resume_IIITV.pdf) |

All four are one page. The master resume (`master.tex`, everything) is built but never published.

## How it works

```mermaid
flowchart LR
    A["bullets.md<br/>(all bullets, with IDs)"] -->|tools/build_bank.py| B["bank.tex<br/>(generated)"]
    B --> C["master.tex<br/>variants/*.tex"]
    S["src/resume.sty<br/>src/education.tex"] --> C
    C -->|"latexmk<br/>(TeX Live Docker)"| D["PDFs<br/>out/pdf/"]
    D -->|tools/build_site.py| E["web pages<br/>_site/"]
    E -->|GitHub Actions| F["saranshnaik.github.io/resume"]
```

In words:

1. **`bullets.md`** lists every job, project and bullet. Each bullet has a short ID, e.g. `mis-bench`.
2. **Each resume** (`variants/*.tex`, `master.tex`) lists IDs, never bullet text:
   `\Item{mis}{mis-engine, mis-bench}` = the "mis" project heading plus those two bullets.
3. **The build** turns `bullets.md` into LaTeX, compiles every resume, and **fails if a variant is not exactly one page**.
4. **GitHub Actions** runs that build on every push and publishes the PDFs and pages.

## What's where

| Path | What it is |
|---|---|
| `bullets.md` | The bullet bank. Format rules are at the top of the file. |
| `variants/ml.tex`, `sde.tex`, `security.tex` | The three one-page resumes (my own style). |
| `variants/iiitv.tex` | Institute-format resume. **Its preamble is fixed by the institute; don't edit it.** |
| `master.tex` | Everything, for reference and tailoring. Not published. |
| `src/resume.sty` | Shared style + header (name, phone, email, links). |
| `src/education.tex` | Education section shared by ml/sde/security/master. |
| `public/institute_logo.png` | Logo used by `iiitv.tex`. |
| `tools/build.sh` | Builds all PDFs into `out/pdf/` and checks page counts. |
| `tools/build_bank.py` | `bullets.md` → `src/generated/bank.tex`. |
| `tools/build_site.py`, `site/` | Builds the web pages into `_site/`. |
| `.github/workflows/build.yml` | The GitHub Action (build + deploy). |

## How to update

### The quick way (browser only, no tools)

1. On GitHub, open the file (usually `bullets.md`), click the pencil, edit, **Commit changes**.
2. Open the **Actions** tab. In about 2 minutes the run turns green and the live pages are updated.
3. If it turns red, open the run, read the error (see [When the build fails](#when-the-build-fails)), fix, commit again.
   The live pages keep the last good version until a run succeeds.

### Common changes

**Reword a bullet.** Edit its text in `bullets.md`. Every resume using that ID changes.

**Add a bullet.** Add a line under the right entry in `bullets.md`:

```
- `rl-newthing` [ml] Text of the bullet, **bold** allowed, 50% and <300 ms are fine as typed
```

Then add the ID to a resume, e.g. in `variants/ml.tex`: `\Item{rl}{rl-headline, rl-newthing}`.

**Add a project or job.** Add an entry to `bullets.md`:

```
### `myproj` My Project Title
> tech: Python, FastAPI | link: https://github.com/saranshnaik/myproj | date: Jan 2027

- `myproj-what` [sde] What I built and the number that proves it
```

For a job use `> role: ... | org: ... | date: ... | place: ...` instead of the `tech:` line.
Then use it in a resume: `\Item{myproj}{myproj-what}`.

**Choose what a resume shows.** Edit the `\Item{...}{...}` lines in that `variants/*.tex` file. Order of lines = order on the page.

**Skills.** Written directly in each `variants/*.tex` (`\Skill{Label}{items}` lines).

**Education.** `src/education.tex` (ml/sde/security/master) and the Education block in `variants/iiitv.tex`.

**Name, phone, email, links.** `\ResumeHeader` in `src/resume.sty`. The tagline ("Open to ... roles") is the argument of `\ResumeHeader{...}` in each variant.
The institute format has no contact line by design.

**Institute-format bullets.** `variants/iiitv.tex` uses its own shorter bullets, tagged `iiitv` in `bullets.md` (e.g. `mis-iiitv`).
Edit those, or reference other IDs with `\BI{id}`. Project headings in that file are written inline.

**Add a new variant** (e.g. `data.tex`), in four places:
1. copy `variants/sde.tex` to `variants/data.tex` and edit it;
2. `tools/build.sh`: add it to the `for f in ...` and `for v in ...` lists;
3. `tools/build_site.py`: add a row to `VARIANTS`;
4. `.github/workflows/build.yml`: add `out/pdf/data.pdf` to the upload list.

### Build and preview on your PC (Docker)

Start Docker Desktop, then from the repo folder in PowerShell:

```powershell
docker run --rm -v "${PWD}:/work" -w /work texlive/texlive:latest sh tools/build.sh
docker run --rm -v "${PWD}:/work" -w /work texlive/texlive:latest python3 tools/build_site.py
```

PDFs: `out/pdf/`. Web pages: open `_site/index.html`. (In Git Bash use `"$PWD:/work"`.)
The first run downloads the TeX Live image (several GB).

### Manual fallback (no Docker, no Actions)

**Compile on Overleaf:**
1. Run `python tools/build_bank.py` (plain Python, no other tools). It writes `src/generated/bank.tex`.
2. Upload `master.tex`, `variants/`, `src/` (including `src/generated/`) and `public/` to a new Overleaf project.
3. Copy `src/resume.sty` and `public/institute_logo.png` to the project root, so LaTeX finds them.
4. Set the main document to the variant you want (e.g. `variants/ml.tex`) and compile.

**Republish the pages without changing anything:** Actions tab → **Build resumes and deploy pages** → **Run workflow**.

**Pages setting** (only if the site ever disappears): Settings → Pages → Source: **GitHub Actions**.

## When the build fails

| Error in the log | Meaning and fix |
|---|---|
| `ERROR: ml.tex must be exactly 1 page` | Too much content. Shorten or remove a bullet in that variant. |
| `Unknown bullet id 'xyz'` / `Unknown entry id` | Typo in a `\Item{...}` line, or the ID is missing from `bullets.md`. |
| `line N: bad bullet line` / `bad metadata line` | A line in `bullets.md` breaks the format (see the top of that file). |
| `duplicate bullet id` | Two bullets share an ID; rename one. |
| `unbalanced ** in` | A `**bold**` is missing its closing `**`. |
| `WARNING: ... overfull line(s)` | Not fatal: a line is slightly too wide. Shorten it if it looks cut off. |
| Docker: `failed to connect to the docker API` | Docker Desktop is not running. Start it. |

## Private folder (local only)

`private/` is git-ignored and exists only on my PC. The build uses it if present and works without it (as in CI).

| File | Purpose |
|---|---|
| `private/bullets.md` | Bank entries not for the public repo; merged into local builds only. |
| `private/master-extra.tex` | Extra master sections (e.g. on-hold projects). |
| `private/notes.md` | Notes and open questions. |

Variants must only use public IDs, or CI fails with `Unknown bullet id`.
