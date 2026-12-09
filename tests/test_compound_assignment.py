from sloperator.runner import run_source


def run(source: str) -> str:
    result = run_source(source)
    assert result.stderr == "", result.stderr
    assert result.exit_code == 0
    return result.stdout


def fails(source: str) -> str:
    result = run_source(source)
    assert result.exit_code == 1
    return result.stderr.rstrip("\n")


def test_plus_equal_adds_to_the_current_value():
    source = """slop n = 2✨
n += 3 * 4✨
hallucinate(n)✨"""
    assert run(source) == "14\n"


def test_plus_equal_concatenates_strings():
    source = """slop greeting = “hello”✨
greeting += “, ” + “slop”✨
hallucinate(greeting)✨"""
    assert run(source) == "hello, slop\n"


def test_plus_equal_evaluates_the_right_hand_side_first():
    source = """slop n = 2✨
clanker bump() {
    n = 100✨
    ship 1✨
}
n += bump()✨
hallucinate(n)✨"""
    assert run(source) == "101\n"


def test_plus_equal_updates_the_nearest_shadowing_binding():
    source = """slop n = 1✨
{
    slop n = 2✨
    n += 10✨
    hallucinate(n)✨
}
hallucinate(n)✨"""
    assert run(source) == "12\n1\n"


def test_plus_equal_walks_up_to_an_enclosing_binding():
    source = """slop n = 1✨
{
    {
        n += 5✨
    }
}
hallucinate(n)✨"""
    assert run(source) == "6\n"


def test_plus_equal_mutates_function_parameters():
    source = """clanker bump(n) {
    n += 100✨
    ship n✨
}
hallucinate(bump(5))✨"""
    assert run(source) == "105\n"


def test_plus_equal_can_use_its_own_result_repeatedly():
    source = """slop n = 1✨
n += 1✨
n += 2✨
n += 3✨
hallucinate(n)✨"""
    assert run(source) == "7\n"


def test_plus_equal_rejects_loadbearing_targets():
    source = """loadbearing n = 1✨
n += 2✨"""
    assert fails(source) == ("SlopLang runtime error at line 2: cannot assign to loadbearing 'n'")


def test_plus_equal_rejects_undefined_targets():
    assert fails("n += 2✨") == "SlopLang runtime error at line 1: undefined variable 'n'"


def test_plus_equal_rejects_mixed_types():
    source = """slop n = 1✨
n += “two”✨"""
    assert fails(source) == (
        "SlopLang runtime error at line 2: operands of '+=' must both be numbers "
        "or both be strings, got number and string"
    )


def test_plus_equal_rejects_boolean_arithmetic():
    source = """slop n = 1✨
n += ✅✨"""
    assert fails(source) == (
        "SlopLang runtime error at line 2: operands of '+=' must both be numbers "
        "or both be strings, got number and boolean"
    )
