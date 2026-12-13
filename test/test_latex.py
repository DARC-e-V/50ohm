import pytest

from renderer.question_html_renderer import QuestionHtmlRenderer


@pytest.mark.parametrize(
    ("source", "expected"),
    [
        ("je~1,5 Volt", "je&#160;1,5 Volt"),
        (r"~$\qty{1,5}{\volt}$", r"&#160;$\qty{1,5}{\volt}$"),
        (r"\dots", "&hellip;"),
    ],
)
def test_question_latex_text(source, expected):
    with QuestionHtmlRenderer() as renderer:
        assert renderer.render_text(source) == expected
