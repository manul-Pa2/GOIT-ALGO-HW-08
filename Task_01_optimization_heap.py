import heapq
from typing import List, Tuple

def min_cable_connection_cost(lengths: List[int]) -> Tuple[int, List[tuple]]:
    if not lengths:
        return 0, []
    if len(lengths) == 1:
        return 0, []

    heap = lengths[:]      # копія
    heapq.heapify(heap)      # мін-купа

    total_cost = 0
    steps = []

    while len(heap) > 1:
        a = heapq.heappop(heap)       # найменший
        b = heapq.heappop(heap)       # другий найменший
        cost = a + b
        total_cost += cost
        steps.append((a, b, cost, cost))
        heapq.heappush(heap, cost)     # новий кабель назад у купу

    return total_cost, steps


# -------- Test ---------------

lengths = [8, 4, 6, 12]
total, steps = min_cable_connection_cost(lengths)

print("Мінімальні витрати:", total)
print("Кроки з'єднання:")
for a, b, cost, new_len in steps:
    print(f" {a} + {b} = {new_len} (вартість {cost})")
