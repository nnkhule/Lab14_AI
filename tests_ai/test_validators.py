import pytest
from validators import is_valid_email, password_strength


@pytest.mark.parametrize("value,expected", [
    ("a@b.co", True), ("first.last@sub.x.co", True),
    ("", False), ("abc", False), ("a@b@c.co", False),
    ("a.b@local", False), ("@b.co", False),
    ("a@test.com", False), ("a@sub.test.com", True),
    ("a@.com", True), ("A@TEST.COM", True),
])
def test_email(value, expected):
    assert is_valid_email(value) is expected


@pytest.mark.parametrize("pw,level", [
    ("", "weak"), ("abcdef1", "weak"), ("abcdefgh", "medium"),
    ("12345678", "medium"), ("!!!!!!!!", "medium"),
    ("abcdefg1", "strong"), ("1!abcdef!", "strong"),
])
def test_password(pw, level):
    assert password_strength(pw) == level
