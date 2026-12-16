Codex (GPT-6) · 2026-12-16 · Заавраас боловсруулсан ажлын prompt ба хариу

1. Зөвхөн функцийн кодын зан төлөвөөс pytest бич. Гаралт tests_ai_code_only/test_observed.py. @x болон a@b@c.co-г зөвшөөрдөг.
2. Starter дахь validators.py файлыг бүхэлд нь ашигла. Код зөрвөл docstring-ийг баримтлан pytest бич. Гаралт tests_ai/test_validators.py. Ганц @, домэйны цэг, хоосон угтвар, test.com, 7 ба 8 тэмдэгтийн заагийг тусгаарлав.

## Хадгалсан гаралт

Доорх нь репод хадгалсан файлын бүтэн агуулга. Чатын эх бичлэг тусдаа хадгалагдаагүй.

### tests_ai_code_only/test_observed.py

~~~py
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
~~~

### tests_ai/test_validators.py

~~~py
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
~~~
