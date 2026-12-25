class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        def checkRows():
            for row in board: 
                nums = {}
                for val in row:
                    if val == ".": continue

                    count = nums.get(val, 0)
                    if count == 0:
                        nums[val] = 1
                    else:
                        return False
            return True

        def checkColumns():
            for currCol in range(9):
                colValues = board[:][currCol]
                nums = {}
                for val in colValues: 
                    if val == ".": continue

                    count = nums.get(val, 0)
                    if count == 0:
                        nums[val] = 1
                    else:
                        return False
            return True

        
        def checkSubBox():
            for row in range(3, 9, 3):
                for col in range(3, 9, 3):
                    values = board[:row][:col]
                    nums = {}
                    for values_r in range(3):
                        for values_c in range(3):
                            value = values[values_r][values_c]
                            if value == ".":
                                continue
                            count = nums.get(value, 0)
                            if count == 0:
                                nums[value] = 1
                            else:
                                return False
            return True
        

        return (checkRows() and checkColumns() and checkSubBox())
