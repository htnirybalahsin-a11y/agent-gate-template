"""Minimal Python baseline."""


def greet(name: str) -> str:
    return f"Hello, {name}!"


def test_greet() -> None:
    assert greet("gate") == "Hello, gate!"
