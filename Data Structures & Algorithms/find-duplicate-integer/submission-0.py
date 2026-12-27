class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        visited = {}    
        
        for n in nums: 
            isVisited = visited.get(n, False)

            if isVisited:
                return n
            
            visited[n] = True
