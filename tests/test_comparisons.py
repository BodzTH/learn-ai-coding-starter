from sloperator.runner import run_source


def test_comparison_binds_more_tightly_than_equality():
    result = run_source("hallucinate(1 < 2 == ✅)✨")

    assert result.stdout == "✅\n"
    assert result.stderr == ""
    assert result.exit_code == 0
