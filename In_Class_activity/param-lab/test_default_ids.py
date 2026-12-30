import pytest

@pytest.mark.parametrize("users", [
    {"name": "Alice", "age": 30},
    {"name": "Bob", "age": 25},
])

def test_user_has_name(users):
    assert "name" in users
