class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        s = 0
        f = 1

        while not s == f: 
            s = nums[s]
            f = nums[nums[f]]
        
        return nums[s]

