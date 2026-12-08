def safe_aggregate(values):
    total = 0
    count = 0
    skipped = []

    for value in values:
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            total += value
            count += 1
        else:
            skipped.append(value)

    mean = total / count if count else None

    return {"sum": total, "count": count, "mean": mean, "skipped": skipped}

data = [10, "hello", 3.5, None, True, 20, "world", 7.5, False, 0]
print(safe_aggregate(data))
