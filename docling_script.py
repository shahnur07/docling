#!/usr/bin/env python3
"""
Simple Python script to process documents using Docling.
This script converts a document to Markdown format and prints the result.
"""

import argparse
import sys
from docling.document_converter import DocumentConverter

def main():
    parser = argparse.ArgumentParser(description="Convert a document to Markdown using Docling.")
    parser.add_argument("input_file", help="Path to the input document file (e.g., PDF, DOCX, etc.)")
    args = parser.parse_args()

    try:
        print("Initializing document converter...")
        # Initialize the document converter
        converter = DocumentConverter()

        print(f"Converting document: {args.input_file}")
        # Convert the document
        result = converter.convert(args.input_file)

        print("Exporting to Markdown...")
        # Export to Markdown and print
        markdown_output = result.document.export_to_markdown()
        print("Conversion complete. Output:")
        print(markdown_output)

    except Exception as e:
        print(f"Error processing document: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()