"""
PDF page-level grep for source-paper extraction.

Used when `pdftotext -layout` is not available and a
quick targeted extraction from a PDF is needed before deciding
whether to do a full text dump.

Usage:
    python scripts/pdf_grep.py <pdf> <regex>[,<regex>,...] [--pages N-M]

Examples:
    # Find observation-period markers in the first 30 pages (German text)
    python scripts/pdf_grep.py paper.pdf \
        "Beobachtungs,Datenstand,Stichtag,\b201[0-9]\b" --pages 1-30

    # Default: scan all pages
    python scripts/pdf_grep.py paper.pdf "Limitations|funding"

Output: per matching page, the line(s) that hit any of the regexes,
with the page number prefixed. Patterns are joined as alternation,
case-insensitive.

Dependency: pypdf (pure-Python). Install with:
    python -m pip install --user pypdf
"""

import argparse
import re
import sys

from pypdf import PdfReader


def parse_page_range(spec: str, n_pages: int) -> range:
    if not spec:
        return range(n_pages)
    if "-" in spec:
        a, b = spec.split("-", 1)
        start = max(1, int(a)) - 1
        end = min(n_pages, int(b))
    else:
        start = max(1, int(spec)) - 1
        end = start + 1
    return range(start, end)


def main() -> int:
    ap = argparse.ArgumentParser(description="Page-level grep for PDFs.")
    ap.add_argument("pdf", help="Path to PDF file")
    ap.add_argument(
        "needles",
        help="Comma-separated list of regex needles (joined by | as alternation, case-insensitive)",
    )
    ap.add_argument(
        "--pages",
        default="",
        help="Page range, 1-indexed inclusive (e.g. '1-30' or '42'). Default: all pages.",
    )
    args = ap.parse_args()

    reader = PdfReader(args.pdf)
    n_pages = len(reader.pages)
    page_range = parse_page_range(args.pages, n_pages)

    needles = [n.strip() for n in args.needles.split(",") if n.strip()]
    pat = re.compile("|".join(needles), re.IGNORECASE)

    print(f"=== {args.pdf} has {n_pages} pages; scanning {len(page_range)} ===\n")
    any_hit = False
    for i in page_range:
        txt = reader.pages[i].extract_text() or ""
        hits = [ln for ln in txt.splitlines() if pat.search(ln)]
        if hits:
            any_hit = True
            print(f"--- page {i + 1} ---")
            for h in hits:
                print(h.strip())
            print()
    if not any_hit:
        print("(no matches)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
