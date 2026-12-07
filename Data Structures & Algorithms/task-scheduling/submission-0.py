from collections import Counter, deque
import heapq

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        heap = list(Counter(tasks).values())
        heapq.heapify_max(heap)

        cooldown = deque()
        time = 0

        while heap or cooldown:
            time += 1

            while cooldown and cooldown[0][1] <= time:
                remaining, _ = cooldown.popleft()
                heapq.heappush_max(heap, remaining)

            if heap:
                remaining = heapq.heappop_max(heap) - 1

                if remaining > 0:
                    cooldown.append((remaining, time + n + 1))

        return time