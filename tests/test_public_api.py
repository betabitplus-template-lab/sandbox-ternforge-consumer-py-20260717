from example_python_library import answer
from py_lib_runtime import validate_positive_int
from py_lib_testkit import normalize_json_body


def test_answer() -> None:
    assert answer() == 42


def test_user_extension() -> None:
    assert "user".upper() == "USER"


def test_split_tooling_dependencies() -> None:
    assert validate_positive_int(field_name="count", value=3) == 3
    assert normalize_json_body(b'{"answer": 42}') == {"answer": 42}
