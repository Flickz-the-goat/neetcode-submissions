class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        def distances(x, y):
            return math.sqrt( (x ** 2) + (y ** 2) )
        distances = [[distances(x,y), x, y] for x,y in points]

        heapq.heapify(distances)

        res = []

        for _ in range(k):
            _, x, y = heapq.heappop(distances)
            res.append([x, y])
        
        return res