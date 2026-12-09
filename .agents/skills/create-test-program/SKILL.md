---
name: create-test-program
description: Create a runnable SlopLang example and an exact-output regression test for a given language feature.
---

# Create Test Program

Given a language feature, produce a runnable example program and an exact-output test.

## Steps

1. Read `docs/spec.md` to confirm the feature's syntax, semantics, and expected output.
2. Create an example program in `examples/<name>.slop` that exercises the feature and prints a non-empty, deterministic result via `hallucinate(...)`.
3. Run it with `uv run sloperator.py examples/<name>.slop` to capture its exact stdout.
4. Add an exact-output test to `tests/test_example_outputs.py` that runs the example (or an equivalent source string) and asserts the exact stdout, stderr, and exit code.
5. Run `uv run ruff format` and the relevant pytest test to confirm everything passes.

## Conventions

- Examples must exit cleanly (`0`) and print non-empty output (see `tests/test_examples.py`).
- Tests assert exact stdout including the trailing newline, empty stderr, and exit code 0.
- Use the Unicode SlopLang syntax: `✨` ends statements, `“ ”` for strings, `✅`/`❌` for booleans.
- Keep the example minimal but illustrative of the feature.
