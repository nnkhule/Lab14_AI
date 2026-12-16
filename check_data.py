import csv
import re
import sys
from collections import defaultdict


def check(path):
    with open(path, encoding="utf-8-sig", newline="") as source:
        rows = list(csv.DictReader(source))
    print(f"Нийт {len(rows)} мөр")
    if len(rows) != 20:
        print("Мөрийн тоо 20 байх ёстой")
    emails = defaultdict(list)
    for n, row in enumerate(rows, 2):
        for key in ("name", "email", "age", "country", "role"):
            if not (row.get(key) or "").strip():
                print(f"Мөр {n}: {key} хоосон")
        email = row.get("email")
        if email:
            emails[email.strip().casefold()].append(n)
            if not re.fullmatch(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+", email):
                print(f"Мөр {n}: email={email} формат буруу")
        age = row.get("age")
        if age and not (age.isdecimal() and 0 < int(age) < 120):
            print(f"Мөр {n}: age={age} бүхэл тоо 1–119 байх ёстой")
    for email, numbers in emails.items():
        if len(numbers) > 1:
            print(f"Мөр {numbers}: {email} давхардсан")


if __name__ == "__main__":
    check(sys.argv[1])
