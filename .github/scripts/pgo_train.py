#!/usr/bin/env python3
"""Minify the pages of built MkDocs sites, so that an instrumented build records which code is hot.

Only the extension module is imported: the training also runs in containers of
other architectures, where MkDocs isn't installed.
"""

from __future__ import annotations

import sys
from pathlib import Path

from mkdocs_minify_html_plugin._minify_html import Minifier  # noqa: PLC2701

# The plugin's defaults, see MinifyHtmlConfig.
MINIFIER = Minifier(
    allow_noncompliant_unquoted_attribute_values=False,
    allow_optimal_entities=False,
    allow_removing_spaces_between_attributes=False,
    keep_closing_tags=False,
    keep_comments=False,
    keep_html_and_head_opening_tags=False,
    keep_input_type_text_attr=True,
    keep_ssi_comments=False,
    minify_css=True,
    minify_doctype=False,
    minify_js=True,
    preserve_brace_template_syntax=False,
    preserve_chevron_percent_template_syntax=False,
    remove_bangs=False,
    remove_processing_instructions=False,
)


def main() -> None:
    paths = sorted(Path(sys.argv[1]).rglob("*.html"))
    if not paths:
        sys.exit(f"No HTML files in {sys.argv[1]}")
    for path in paths:
        MINIFIER.minify(path.read_text("utf-8"))


if __name__ == "__main__":
    main()
