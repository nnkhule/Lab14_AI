from check_staff import load, Counter

rows = load("staff.csv")
for key in rows[0][1]:
    counts = Counter(r[key] for _, r in rows)
    print(key, len(counts), "distinct, blank:", sum(v for k,v in counts.items() if not k.strip()))
    for value, count in counts.items():
        print(count, repr(value))
