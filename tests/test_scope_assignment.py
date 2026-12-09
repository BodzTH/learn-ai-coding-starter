from sloperator.runner import run_source


def run(source: str) -> str:
    result = run_source(source)
    assert result.stderr == "", result.stderr
    assert result.exit_code == 0
    return result.stdout


def test_assignment_updates_nearest_binding():
    source = """slop score = 1✨
{
    slop score = 2✨
    {
        score = 3✨
    }
    hallucinate(score)✨
}
hallucinate(score)✨"""
    assert run(source) == "3\n1\n"


def test_nested_assignment_preserves_outer_binding():
    source = """slop n = 10✨
{
    slop n = 20✨
    {
        n = 30✨
    }
    hallucinate(n)✨
}
hallucinate(n)✨"""
    assert run(source) == "30\n10\n"


def test_assignment_walks_up_to_enclosing_binding():
    source = """slop x = 1✨
{
    {
        x = 2✨
    }
}
hallucinate(x)✨"""
    assert run(source) == "2\n"


def test_assignment_updates_global_when_no_shadow_exists():
    source = """slop n = 1✨
{
    n = 2✨
}
hallucinate(n)✨"""
    assert run(source) == "2\n"


def test_function_local_shadow_does_not_touch_global():
    source = """slop n = 1✨
clanker bump(n) {
    n = n + 100✨
    ship n✨
}
hallucinate(bump(5))✨
hallucinate(n)✨"""
    assert run(source) == "105\n1\n"
