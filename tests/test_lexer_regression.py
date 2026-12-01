import re
import sys

import pytest

from sloperator.lexer import tokenize


def test_number_beyond_python_digit_limit_raises_value_error():
    """Guard the lexer's uncaught int() limit error for huge numeric literals."""
    limit = sys.get_int_max_str_digits()
    if limit == 0:
        pytest.skip("Python integer string conversion limit is disabled")

    source = "9" * (limit + 1)
    message = f"Exceeds the limit ({limit} digits) for integer string conversion"
    with pytest.raises(ValueError, match=re.escape(message)):
        tokenize(source)
