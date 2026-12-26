class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # find if cars intersect
        n = len(position)
        combined = []
        for i in range(n):
            combined.append([position[i], speed[i]])
        def func(x):
            return x[0]
        
        cars = sorted(combined, key=func, reverse=True)
        stack = []
        carFleets = 0

        times = []
        for car in cars:
            times.append((target - car[0]) / car[1])
        
        for i in range(len(times)):
            if (len(stack) != 0) and (times[i] > stack[-1]):
                carFleets += 1
                stack.pop()
                stack.append(times[i])
            elif len(stack) == 0:
                stack.append(times[i])

        return carFleets + 1

