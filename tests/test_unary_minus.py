import pytest

from sloperator.runner import run_source


@pytest.mark.parametrize("operand", ["✅", "❌"])
def test_unary_minus_rejects_booleans(operand: str):
    """Regression: bool is a subclass of int in Python and must not be negated."""
    result = run_source(f"hallucinate(-{operand})✨")

    assert result.stdout == ""
    assert result.stderr == (
        "SlopLang runtime error at line 1: operand of unary '-' must be a number, got boolean\n"
    )
    assert result.exit_code == 1
