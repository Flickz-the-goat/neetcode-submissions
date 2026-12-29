class TimeMap:

    def __init__(self):
        self.timeMap = {}
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        arr = self.timeMap.get(key, [])
        arr.append([timestamp, value])
        self.timeMap[key] = arr
        
        
    def search(self, arr: List, target: int) -> str:
        l = 0
        r = len(arr) - 1
        res = ""

        while l <= r:
            mid = (l + r) // 2

            if arr[mid][0] == target:
                return arr[mid][1]
            elif arr[mid][0] < target:
                res = arr[mid][1]
                l = mid + 1
            else:
                r = mid - 1
        return res

    def get(self, key: str, timestamp: int) -> str:
        arr = self.timeMap.get(key, "")
        if arr == "":
            return ""
        return self.search(arr, timestamp)
