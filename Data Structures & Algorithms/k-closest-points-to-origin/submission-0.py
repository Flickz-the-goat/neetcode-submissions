class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        points = [[-x, -y] for x,y in points]
        heapq.heapify(points)

        while len(points) != k:
            heapq.heappop(points)
        
        res = []
        while len(points) > 0:
            p = heapq.heappop(points)
            res.append([-p[0], -p[1]])
        
        return res