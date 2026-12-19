"""mela-letterhead — Markdown to branded PDF, in any language.

A thin, configuration-driven layer over Pandoc and Typst: you write Markdown,
describe your letterhead once in ``letterhead.yaml``, and get PDFs on your own
paper — header band, running header, footer with your legal details — in
whatever language each document declares.
"""

# Kept in step with pyproject.toml by hand; the release workflow refuses a tag
# that disagrees with either of them.
__version__ = "0.10.0"
__author__ = "Luca Visciola (Melasistema)"
__license__ = "MIT"

__all__ = ["__version__", "__author__", "__license__"]
