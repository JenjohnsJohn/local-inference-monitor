import math


def summary(samples):
    times = []
    failed = 0
    for value in samples:
        if value is None:
            failed += 1
        elif type(value) not in (int, float) or not math.isfinite(value) or value < 0:
            raise ValueError("invalid latency")
        else:
            times.append(value)
    times.sort()
    rank = (95 * len(times) + 99) // 100
    return {"ok": len(times), "failed": failed, "p95_ms": times[rank-1] if times else None}
