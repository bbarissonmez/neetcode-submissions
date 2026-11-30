import heapq

class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.struct = nums
        self.n = k
        heapq.heapify(self.struct)

        while len(self.struct) > self.n:
            heapq.heappop(self.struct)

    def add(self, val: int) -> int:
        heapq.heappush(self.struct, val)

        if len(self.struct) > self.n:
            heapq.heappop(self.struct)

        return self.struct[0]