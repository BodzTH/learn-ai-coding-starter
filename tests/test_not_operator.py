import pytest

from sloperator.runner import run_source


def test_unary_not_flips_booleans():
    result = run_source("hallucinate(!✅, !❌, !!✅)✨")

    assert result.stdout == "❌ ✅ ✅\n"
    assert result.stderr == ""
    assert result.exit_code == 0


@pytest.mark.parametrize(
    ("operand", "type_name"),
    [
        ("1", "number"),
        ("“hi”", "string"),
    ],
)
def test_unary_not_rejects_non_booleans(operand: str, type_name: str):
    result = run_source(f"hallucinate(!{operand})✨")

    assert result.stdout == ""
    assert result.stderr == (
        f"SlopLang runtime error at line 1: "
        f"operand of unary '!' must be a boolean, got {type_name}\n"
    )
    assert result.exit_code == 1
