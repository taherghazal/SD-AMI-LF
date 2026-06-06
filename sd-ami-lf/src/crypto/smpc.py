from typing import Iterable

def secure_sum(values: Iterable[float]) -> float:
    return float(sum(values))


def average_from_secure_sum(values: Iterable[float]) -> float:
    vals = list(values)
    return secure_sum(vals) / max(len(vals), 1)
