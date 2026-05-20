"""Task 3: minimize the total cost of connecting network cables.

The optimal strategy is greedy: always connect the two shortest cables first.
This module uses `heapq` to implement the min-heap required by the task.
"""

import heapq
from typing import Iterable, List

NO_CABLES_COST = 0
MINIMUM_CABLES_TO_CONNECT = 2


def min_connection_cost(cables: Iterable[int]) -> int:
    """Return the minimum total cost of connecting all cables.

    The function repeatedly extracts the two shortest cables, connects them,
    and pushes the combined length back into the heap.
    """

    heap: List[int] = list(cables)

    if len(heap) < MINIMUM_CABLES_TO_CONNECT:
        return NO_CABLES_COST

    heapq.heapify(heap)

    total_cost = 0

    while len(heap) > 1:
        first = heapq.heappop(heap)
        second = heapq.heappop(heap)

        merged_length = first + second
        total_cost += merged_length

        heapq.heappush(heap, merged_length)

    return total_cost


def main() -> None:
    """Run a small demonstration for the cable-connection task."""

    # Expanded example set of cable lengths for demo/testing
    example_cables = [4, 3, 2, 6, 15, 7, 8, 1, 12, 20, 5, 9]

    print("Minimum connection cost:", min_connection_cost(example_cables))


if __name__ == "__main__":
    main()
