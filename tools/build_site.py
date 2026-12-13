"""Build the GitHub Pages site from out/public/*.pdf into _site/.

_site/index.html                  links to the 3 variants
_site/<slug>/index.html           one live page per variant (PDF embed + PNG for phones)
_site/<slug>/page.png             page render (ghostscript)
_site/pdf/Saransh_Naik_Resume_<Name>.pdf   stable direct PDF links
The master resume is deliberately NOT published.

Usage: python3 tools/build_site.py   (needs ghostscript `gs`; runs in the TeX Live image)
"""
from __future__ import annotations

import html
import os
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PDF_DIR = ROOT / "out" / "public"
SITE = ROOT / "_site"
TEMPLATES = ROOT / "site"

# slug, source pdf, display name, file label, one-line description
VARIANTS = [
    ("ml", "ml.pdf", "ML / AI", "ML", "Machine learning, LLM systems and reinforcement learning."),
    ("sde", "sde.pdf", "Software Engineering", "SDE", "Backend, systems and full-stack engineering."),
    ("security", "security.pdf", "Security & Privacy", "Security",
     "Privacy-preserving ML, LLM data-leakage prevention and secure engineering."),
    ("iiitv", "iiitv.pdf", "Institute format", "IIITV",
     "IIIT Vadodara placement format, covering SDE and AI/ML roles."),
]


def render(template: str, **values: str) -> str:
    text = (TEMPLATES / template).read_text(encoding="utf-8")
    for key, value in values.items():
        text = text.replace("{{" + key + "}}", value)
    return text


def main() -> int:
    missing = [v[1] for v in VARIANTS if not (PDF_DIR / v[1]).exists()]
    if missing:
        print(f"missing PDFs in {PDF_DIR}: {missing}. Run tools/build.sh first.", file=sys.stderr)
        return 1
    # Files are overwritten in place, never deleted (_site/ is git-ignored build output).
    (SITE / "pdf").mkdir(parents=True, exist_ok=True)
    shutil.copy(TEMPLATES / "style.css", SITE / "style.css")

    updated = datetime.now(timezone.utc).strftime("%d %b %Y")
    sha = os.environ.get("GITHUB_SHA", "")[:7]
    stamp = f"Updated {updated}" + (f" · {sha}" if sha else "")

    cards = []
    for slug, src, name, label, desc in VARIANTS:
        pdf_name = f"Saransh_Naik_Resume_{label}.pdf"
        shutil.copy(PDF_DIR / src, SITE / "pdf" / pdf_name)
        page_dir = SITE / slug
        page_dir.mkdir(exist_ok=True)
        subprocess.run(
            ["gs", "-q", "-dSAFER", "-dBATCH", "-dNOPAUSE", "-sDEVICE=png16m", "-r200",
             "-dTextAlphaBits=4", "-dGraphicsAlphaBits=4", "-dFirstPage=1", "-dLastPage=1",
             f"-sOutputFile={page_dir / 'page.png'}", str(PDF_DIR / src)],
            check=True,
        )
        current = ' aria-current="page"'
        nav = " ".join(
            f'<a href="../{s}/"{current if s == slug else ""}>{html.escape(n)}</a>'
            for s, _, n, _, _ in VARIANTS
        )
        (page_dir / "index.html").write_text(
            render("page.html", name=html.escape(name), pdf=f"../pdf/{pdf_name}",
                   nav=nav, stamp=html.escape(stamp), desc=html.escape(desc)),
            encoding="utf-8",
        )
        cards.append(
            f'<li><a class="card" href="{slug}/"><span class="card-title">{html.escape(name)}</span>'
            f'<span class="card-desc">{html.escape(desc)}</span></a>'
            f'<a class="card-pdf" href="pdf/{pdf_name}">PDF</a></li>'
        )
        print(f"site: {slug}/ + pdf/{pdf_name}")

    (SITE / "index.html").write_text(
        render("index.html", cards="\n      ".join(cards), stamp=html.escape(stamp)),
        encoding="utf-8",
    )
    print(f"site written to {SITE.relative_to(ROOT)}/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
