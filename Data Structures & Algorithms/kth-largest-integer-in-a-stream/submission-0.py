class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k = k 
        self.heap = nums
        heapq.heapify(self.heap)

    def add(self, val: int) -> int:
        heapq.heappush(self.heap, val)
        vals = heapq.nlargest(self.k, self.heap)
        return vals[self.k-1]
