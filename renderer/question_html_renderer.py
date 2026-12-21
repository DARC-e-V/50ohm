from mistletoe import span_token
from mistletoe.base_renderer import BaseRenderer
from mistletoe.span_token import RawText
from mistletoe.span_tokenizer import tokenize

from .latex import LatexDots, LatexEnquote, LatexMathLiteral, LatexNonbreakingSpace, LatexSection, LatexUnderline


class QuestionHtmlRenderer(BaseRenderer):
    def __init__(self):
        super().__init__(LatexNonbreakingSpace, LatexDots, LatexSection, LatexEnquote, LatexUnderline, LatexMathLiteral)

    def __exit__(self, *args):
        # Keep the enclosing Markdown renderer's tokens registered.
        # BaseRenderer.__exit__ would reset all tokens, including its tokens.
        for token in self._extras:
            span_token.remove_token(token)

    def render_text(self, source: str) -> str:
        tokens = tokenize(
            source,
            (LatexMathLiteral, LatexNonbreakingSpace, LatexDots, LatexSection, LatexEnquote, LatexUnderline, RawText),
        )
        return "".join(self.render(token) for token in tokens)

    def render_question(self, question):
        rendered = question.copy()
        for field in ("question", "answer_a", "answer_b", "answer_c", "answer_d"):
            if question.get(field) is not None:
                rendered[field] = self.render_text(question[field])
        return rendered

    def render_latex_nonbreaking_space(self, token):
        return "&#160;"

    def render_latex_dots(self, token):
        return "&hellip;"

    def render_latex_section(self, token):
        return "§"

    def render_latex_enquote(self, token):
        return f"„{self.render_inner(token)}“"

    def render_latex_underline(self, token):
        return f"<u>{self.render_inner(token)}</u>"

    def render_latex_math_literal(self, token):
        return token.content
