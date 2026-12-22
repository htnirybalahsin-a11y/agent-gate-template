from gate_demo import greet


def test_greet() -> None:
    assert greet("gate") == "Hello, gate!"
