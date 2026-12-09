import pytest

from sloperator.errors import SlopSyntaxError
from sloperator.lexer import TokenType, tokenize
from sloperator.parser import parse
from sloperator.parser.ast import Assign, Binary, Block, Literal


def token_types(source: str) -> list[TokenType]:
    return [token.type for token in tokenize(source)]


def parse_source(source: str):
    return parse(tokenize(source))


def test_plus_equal_is_a_single_token():
    assert token_types("x += 1✨") == [
        TokenType.IDENTIFIER,
        TokenType.PLUS_EQUAL,
        TokenType.NUMBER,
        TokenType.SPARKLES,
        TokenType.EOF,
    ]


def test_plus_equal_keeps_its_lexeme():
    (token,) = [token for token in tokenize("+=") if token.type is TokenType.PLUS_EQUAL]
    assert token.lexeme == "+="
    assert token.line == 1


def test_plus_without_equal_is_still_plus():
    assert token_types("x + 1✨") == [
        TokenType.IDENTIFIER,
        TokenType.PLUS,
        TokenType.NUMBER,
        TokenType.SPARKLES,
        TokenType.EOF,
    ]


def test_plus_equals_is_greedy():
    assert token_types("== += = +") == [
        TokenType.EQUAL_EQUAL,
        TokenType.PLUS_EQUAL,
        TokenType.EQUAL,
        TokenType.PLUS,
        TokenType.EOF,
    ]


def test_compound_assignment_parses_as_an_assign_statement():
    (statement,) = parse_source("x += 1✨")
    assert isinstance(statement, Assign)
    assert statement.name.lexeme == "x"
    assert statement.operator.type is TokenType.PLUS_EQUAL
    assert isinstance(statement.value, Literal) and statement.value.value == 1


def test_compound_assignment_parses_into_an_expression_value():
    (statement,) = parse_source("x += 1 + 2 * 3✨")
    assert isinstance(statement, Assign)
    assert statement.operator.type is TokenType.PLUS_EQUAL
    assert isinstance(statement.value, Binary) and statement.value.operator.type is TokenType.PLUS


def test_compound_assignment_works_inside_blocks():
    (block,) = parse_source("{ x += 1✨ }")
    assert isinstance(block, Block)
    (statement,) = block.statements
    assert isinstance(statement, Assign) and statement.operator.type is TokenType.PLUS_EQUAL


def test_compound_assignment_is_not_an_expression():
    with pytest.raises(SlopSyntaxError, match=r"expected '\)' after arguments, found '\+='"):
        parse_source("hallucinate(x += 1)✨")


def test_compound_assignment_still_requires_an_identifier_target():
    with pytest.raises(SlopSyntaxError, match=r"expected ✨ after expression, found '\+='"):
        parse_source("1 += 2✨")


def test_plain_assignment_still_parses_as_equal():
    (statement,) = parse_source("x = 1✨")
    assert isinstance(statement, Assign) and statement.operator.type is TokenType.EQUAL


def test_compound_assignment_ends_like_other_statements():
    with pytest.raises(
        SlopSyntaxError, match=r"expected ✨ after assignment, but reached end of file"
    ):
        parse_source("x += 1")
