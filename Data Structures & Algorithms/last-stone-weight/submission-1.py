class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        inverted = [-s for s in stones]

        heapq.heapify(inverted)

        while len(inverted) > 1:
            y, x = -heapq.heappop(inverted), -heapq.heappop(inverted)

            if x < y: 
                y = y - x 
                heapq.heappush(inverted, -y)
        
        if len(inverted) == 1:
            return -inverted[0]
        else: 
            return 0