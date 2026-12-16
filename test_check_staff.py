"""
Дүрэм бол КОД — тиймээс дүрмийг ч тестлэнэ (Лекц 8).
Хэмжүүр бүрд дор хаяж: нэг "зөрчил олох ёстой" тест, нэг "цэвэр мөрийг
зөрчил гэж тоолохгүй" тест бич (false positive-оос сэргийлнэ).

Ажиллуулах:  pytest -v
"""
from check_staff import check_uniqueness


def row(**kw):
    """Толины бүх дүрмийг хангасан ЦЭВЭР мөр. Шаардлагатай талбараа kw-ээр дар."""
    base = {
        "staff_id": "S10001", "lastname": "Бат", "firstname": "Болд",
        "unit_id": "U01", "unit_name": "Компьютерийн ухааны тэнхим",
        "job_title": "Багш", "education": "Магистр",
        "email": "bold.b@example.edu", "ext_phone": "1234", "room": "304",
        "hire_date": "2015-09-01", "updated_at": "2026-03-01",
    }
    base.update(kw)
    return base


def rows_of(*dicts):
    return [(n, d) for n, d in enumerate(dicts, start=2)]


def test_u1_exact_duplicate_is_found():
    rows = rows_of(row(), row())
    assert [n for n, _ in check_uniqueness(rows)] == [3]


def test_u1_clean_rows_have_no_duplicates():
    rows = rows_of(row(), row(staff_id="S10002", firstname="Сүх", email="sukh.b@example.edu"))
    assert check_uniqueness(rows) == []


import pytest
import check_staff as staff


def test_id_conflict():
    assert check_uniqueness(rows_of(row(), row(lastname="Сүрэн"))) == [(3, "U2")]


def test_same_owner_new_room():
    assert not check_uniqueness(rows_of(row(), row(room="301")))


@pytest.mark.parametrize("field,value", [
    ("email", "  "), ("firstname", "-"), ("room", "мэдээлэл байхгvй"),
    ("ext_phone", "0"), ("education", "мэдээлэл байхгүй"),
])
def test_missing(field, value):
    data = rows_of(row(**{field: value}))
    assert staff.check_completeness(data) == [(2, "C1 " + field)]
    assert not staff.check_validity(data)
    assert not staff.check_consistency(data)


def test_optional_empty():
    assert not staff.check_completeness(rows_of(row(room="", ext_phone="")))


@pytest.mark.parametrize("field,value,code", [
    ("staff_id", "S1234", "V1"), ("email", "a@x.co b@x.co", "V2"),
    ("email", "a@@x.co", "V2"), ("ext_phone", "123", "V3"),
    ("room", "321a", "V4"), ("hire_date", "2026-09-02", "V5"),
    ("hire_date", "2025-02-29", "V5"), ("updated_at", "2026-1-01", "V6"),
])
def test_invalid(field, value, code):
    assert staff.check_validity(rows_of(row(**{field: value}))) == [(2, code)]


def test_valid_formats():
    assert not staff.check_validity(rows_of(row(room="321а", ext_phone="0001", hire_date="2026-09-01")))


def test_spelling():
    data = rows_of(row(firstname="Бoлд"), row(lastname="Бат "), row(job_title="багш"), row(education="MSc"))
    assert staff.check_consistency(data) == [(2, "S1 firstname"), (3, "S1 lastname"), (4, "S2"), (5, "S3")]


def test_cyrillic():
    assert not staff.check_consistency(rows_of(row(firstname="Өлзий-Үүр")))


def test_reference_mismatch():
    assert staff.check_accuracy(rows_of(row(), row(unit_id="U99")), {"U01": "Өөр"}) == [(2, "A2"), (3, "A1")]


def test_reference_match():
    assert not staff.check_accuracy(rows_of(row()), {"U01": row()["unit_name"]})


def test_stale():
    assert staff.check_timeliness(rows_of(row(updated_at="2024-08-31"))) == [(2, "T1")]


def test_cutoff_and_invalid():
    assert not staff.check_timeliness(rows_of(row(updated_at="2024-09-01"), row(updated_at="bad")))


def test_singleton():
    assert staff.k_anonymity(rows_of(row(), row(firstname="Дорж"), row(education="Доктор"))) == [4]


def test_optional_whitespace_is_a_placeholder():
    data = rows_of(row(room=" "), row(ext_phone="  "))
    assert staff.check_completeness(data) == [(2, "C1 room"), (3, "C1 ext_phone")]
    assert staff.check_validity(data) == []
