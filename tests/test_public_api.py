from example_python_library import answer


def test_answer() -> None:
    assert answer() == 42


def test_user_extension() -> None:
    assert "user".upper() == "USER"
