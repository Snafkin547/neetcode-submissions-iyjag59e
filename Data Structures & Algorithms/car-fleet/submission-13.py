import math
class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # Sort by position
        # Calculate times of arrival for each car
        # If a car behind arrives < than the car in front, not count
        # = count anything later than curr
        def arrival(pos, spd):
            return (target - pos)/spd
        
        combined = sorted(zip(position, speed))
        times = [arrival(pos, spd) for pos, spd in combined]
        curr = times[-1]
        res = 1
        for i in range(len(times) - 1, -1, -1):
            if curr < times[i]:
                res += 1
                curr = times[i]
        return res