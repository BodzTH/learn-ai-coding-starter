from sloperator.runner import run_source


def test_string_concatenation_with_empty_strings():
    left_empty = run_source("hallucinate(“” + “slop”)✨")
    right_empty = run_source("hallucinate(“slop” + “”)✨")

    assert left_empty.stdout == "slop\n"
    assert left_empty.stderr == ""
    assert left_empty.exit_code == 0

    assert right_empty.stdout == "slop\n"
    assert right_empty.stderr == ""
    assert right_empty.exit_code == 0


def test_string_concatenation_with_unicode():
    result = run_source("hallucinate(“café” + “✨”)✨")

    assert result.stdout == "café✨\n"
    assert result.stderr == ""
    assert result.exit_code == 0
