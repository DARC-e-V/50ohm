import pytest

from renderer.question_html_renderer import QuestionHtmlRenderer


@pytest.mark.parametrize(
    ("source", "expected"),
    [
        ("je~Wort", "je&#160;Wort"),
        (r"~$\qty{1,5}{\volt}$", r"&#160;$\qty{1,5}{\volt}$"),
        (r"\dots", "&hellip;"),
        (r"\enquote{Text}", "„Text“"),
        (r"\enquote{Text~\dots} und \enquote{mehr}", "„Text&#160;&hellip;“ und „mehr“"),
        (r"\underline{nicht}", "<u>nicht</u>"),
        (r"\S", "§"),
    ],
)
def test_question_latex_text(source, expected):
    with QuestionHtmlRenderer() as renderer:
        assert renderer.render_text(source) == expected
