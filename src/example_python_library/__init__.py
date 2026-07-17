"""Example Python Library public API."""

__all__ = ["answer"]

USER_MARKER = "src-preserved"


def answer() -> int:
    """Return the canonical answer."""
    return 42
