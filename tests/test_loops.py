from sloperator.runner import run_source


def test_while_false_does_not_execute_body():
    result = run_source(
        """ralph ❌ {
    hallucinate(“never”)✨
}
"""
    )

    assert result.stdout == ""
    assert result.stderr == ""
    assert result.exit_code == 0
