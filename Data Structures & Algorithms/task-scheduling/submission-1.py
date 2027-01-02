class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        counts = Counter(tasks)

        heap = [-n for n in counts.values()]
        heapq.heapify(heap)
        currCycle = 0
        queue = collections.deque()

        while heap or queue:
            currCycle += 1
            if heap: 
                t = heapq.heappop(heap)
                t = t + 1

                if t < 0:
                    queue.append((t, currCycle + n))
            
            if queue:
                if queue[0][1] == currCycle:
                    heapq.heappush(heap, queue.popleft()[0])
        
        return currCycle



