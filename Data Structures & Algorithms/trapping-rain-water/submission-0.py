class Solution:
    def trap(self, height: List[int]) -> int: 
        n = len(height)
        if n == 0: 
            return 0
        
        res = 0
        for i in range(1, n-1):
            left_max = max(height[:i])
            right_max = max(height[i+1:])

            fill = min(left_max, right_max) - height[i]

            if fill <= 0:
                continue 
            
            res += fill
        
        return res
        

        