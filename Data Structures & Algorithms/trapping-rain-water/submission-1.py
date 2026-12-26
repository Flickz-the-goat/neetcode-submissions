class Solution:
    def trap(self, height: List[int]) -> int: 
        n = len(height)
        
        if n == 0: 
            return 0
        
        leftMax = [0] * n
        rightMax = [0] * n
        res = 0

        for i in range(n):
            if i == 0:
                leftMax[i] = height[i]
            else:
                leftMax[i] = max(leftMax[i-1], height[i])
        
        for i in range(n-1, 0, -1):
            if i == (n-1):
                rightMax[i] = height[i]
            else:
                rightMax[i] = max(rightMax[i+1], height[i])

        for i in range(n):
            fill = min(rightMax[i], leftMax[i]) - height[i]

            if fill < 0:
                continue
            
            res += fill

        return res


        