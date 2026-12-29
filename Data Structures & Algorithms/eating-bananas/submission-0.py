class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        def eatPiles(k):
            time = 0
            for p in piles:
                time += math.ceil(p / k)
            return time
        
        right = max(piles)
        left = 1
        res = right
        minHours = h

        while left <= right:
            mid = (left + right) // 2
            time = eatPiles(mid)
            if time <= minHours:
                res = mid
            
            if time <= minHours:
                right = mid - 1
            else:
                left = mid + 1
        
        return res