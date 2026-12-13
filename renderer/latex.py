"""Parse the supported LaTeX text constructs in catalog questions."""

import re

from mistletoe.span_token import SpanToken


class LatexNonbreakingSpace(SpanToken):
    """An explicit nonbreaking space in a catalog question."""

    pattern = re.compile(r"(~)")


class LatexDots(SpanToken):
    r"""An ellipsis written as \dots."""

    pattern = re.compile(r"(\\dots)")


class LatexEnquote(SpanToken):
    r"""Quoted text written as \enquote{...}."""

    pattern = re.compile(r"\\enquote\{([^{}]*)\}")


class LatexMathLiteral(SpanToken):
    """Pass $...$ through unchanged for KaTeX."""

    pattern = re.compile(r"\$[^$]*\$")
    parse_inner = False
    parse_group = 0
