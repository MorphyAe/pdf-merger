#!/usr/bin/env python3
"""Merge multiple PDF files into a single PDF from the command line."""

import argparse
import sys
from pathlib import Path

from pypdf import PdfReader, PdfWriter


def merge_pdfs(inputs, output):
    """Merge the given PDF paths, in order, into one file at `output`."""
    writer = PdfWriter()
    for path in inputs:
        path = Path(path)
        if not path.is_file():
            raise FileNotFoundError(f"Input file not found: {path}")
        reader = PdfReader(str(path))
        for page in reader.pages:
            writer.add_page(page)
    with open(output, "wb") as f:
        writer.write(f)


def build_parser():
    parser = argparse.ArgumentParser(
        prog="merge_pdfs",
        description="Merge multiple PDF files into one.",
    )
    parser.add_argument(
        "inputs",
        nargs="+",
        help="PDF files to merge, in the order they should appear",
    )
    parser.add_argument(
        "-o",
        "--output",
        default="merged.pdf",
        help="output file name (default: merged.pdf)",
    )
    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        merge_pdfs(args.inputs, args.output)
    except FileNotFoundError as err:
        print(f"Error: {err}", file=sys.stderr)
        return 1
    except Exception as err:  # unreadable or corrupt PDF, etc.
        print(f"Error while merging: {err}", file=sys.stderr)
        return 1
    print(f"Merged {len(args.inputs)} file(s) into {args.output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
