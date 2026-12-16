import pytest
from validators import is_valid_email, password_strength


@pytest.mark.parametrize("value,expected", [
    ("a@b.co", True), ("a@b@c.co", True), ("@x", True),
    ("a@test.com", False), ("abc", False),
])
def test_observed_email(value, expected):
    assert is_valid_email(value) is expected


@pytest.mark.parametrize("pw,level", [
    ("abc", "weak"), ("abcdefgh", "medium"), ("abcdefg1", "strong"),
])
def test_observed_strength(pw, level):
    assert password_strength(pw) == level
