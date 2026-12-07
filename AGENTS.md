# AGENTS.md

Sloperator is a Python 3.13 tree-walking interpreter for SlopLang. Use `uv` for all Python commands.

## Project layout

- `sloperator.py` — CLI entrypoint (`--check` parses without executing).
- `sloperator/lexer/` -> `sloperator/parser/` -> `sloperator/evaluator/` — interpreter pipeline; `sloperator/runner.py` wires the stages and exposes `run_source`.
- `tests/` — pytest suite; `examples/` — runnable `.slop` programs; `playground/` — local web playground.

## Validation

Run all four from the repository root:

```bash
uv run pytest
uv run ruff format --check
uv run ruff check
uv run ty check
```

Run `uv run ruff format` after any code changes.

## Regression tests

Add a regression test whenever fixing a bug or changing behavior: reproduce the reported case, assert its exact output/error/exit result, and confirm it fails before the fix. Put it near the affected behavior, or in a dedicated test file when it does not fit an existing suite. Also cover new language behavior and edge cases.

Run the comparison precedence regression test with:

```bash
uv run pytest tests/test_comparisons.py -q
```

## Language behavior

SlopLang syntax, semantics, operators, and errors are defined in [docs/spec.md](docs/spec.md). Consult it before changing interpreter behavior.

## Agent task

- "run" means run `bootdev run` from the project root.
- "submit" means run `bootdev run` first, then run `bootdev run -s` only if the run passed (answer the `Continue? [y/N]` prompt with `y`).
