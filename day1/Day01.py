from collections import defaultdict
from heapq import heappop, heappush


def getHeapValue(type: str, val: int, key: str) -> tuple[int, str]:
    if type == "min":
        return (val, key)
    if type == "max":
        return (-val, key)
    raise ValueError("Invalid Input. Please enter min or max.")


def Day01(type: str):
    with open("input.txt", "r") as f:
        lines = f.readlines()
        f.close()

    counts: dict[str, int] = defaultdict(int)
    for i in lines:
        counts[i] += 1

    heap: list[tuple[str, int]] = []
    for key in counts:
        val = counts[key]
        heappush(
            heap, getHeapValue(type, val, key)  # pyright: ignore[reportArgumentType]
        )

    key = 1
    for i in range(3):
        _, val = heappop(heap)
        key *= int(val)

    return key
