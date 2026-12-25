import pytest

from textx import metamodel_from_str
from textx.exceptions import TextXSyntaxError


@pytest.fixture(scope="module")
def string_mm():
    return metamodel_from_str("Root: STRING;")


@pytest.mark.parametrize(
    "model, expected",
    [
        (r"'\\'", "\\\\"),
        (r'"\\"', "\\\\"),
        (r"'a\'b'", "a'b"),
        (r'"a\"b"', 'a"b'),
        (r"'a\\b'", "a\\\\b"),
        ("'a\nb'", "a\nb"),
    ],
)
def test_string_escapes(string_mm, model, expected):
    assert string_mm.model_from_str(model) == expected


@pytest.mark.parametrize("model", [r"'\\' a'", r'"\\" a"', r"'a\\'b'"])
def test_escaped_backslash_does_not_escape_closing_quote(string_mm, model):
    with pytest.raises(TextXSyntaxError):
        string_mm.model_from_str(model)
