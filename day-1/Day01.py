from collections import defaultdict
from heapq import heappop, heappush


def Day01():
    with open("input.txt", "r") as f:
        lines = f.readlines()
        f.close()

    counts: dict[str, int] = defaultdict(int)
    for i in lines:
        counts[i] += 1

    heap: list[tuple[str, int]] = []
    for key in counts:
        val = counts[key]
        heappush(heap, (-val, key))

    print(heap)

    top_3 = []
    for i in range(3):
        top_3.append(heappop(heap))

    print(top_3)

    key = 1
    for count, val in top_3:
        key *= int(val)

    return key


if __name__ == "__main__":
    key = Day01()
    print(key)
