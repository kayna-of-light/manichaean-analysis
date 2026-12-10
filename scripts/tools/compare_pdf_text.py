"""Compare the text of two PDFs page by page (used to check that a rebuilt edition matches the tracked one).

Usage:
    python scripts/tools/compare_pdf_text.py A.pdf B.pdf

Prints page count and a text digest for each file and the page numbers that differ.
Exit code 0 when the text is identical, 1 otherwise. Requires pymupdf.
"""
import hashlib
import sys

import pymupdf


def pages(path):
    with pymupdf.open(path) as doc:
        return [p.get_text() for p in doc]


def digest(texts):
    return hashlib.sha256("\n\f".join(texts).encode("utf-8")).hexdigest()[:16]


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    a, b = pages(sys.argv[1]), pages(sys.argv[2])
    print(f"A: {len(a)} pages, text sha {digest(a)}")
    print(f"B: {len(b)} pages, text sha {digest(b)}")
    if a == b:
        print("identical text")
        return 0
    diff = [i + 1 for i, (x, y) in enumerate(zip(a, b)) if x != y]
    print(f"DIFFERENT pages: {diff[:20]} (+{max(0, len(diff) - 20)} more)")
    return 1


if __name__ == "__main__":
    sys.exit(main())
