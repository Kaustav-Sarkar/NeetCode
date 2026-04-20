import math

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # We find the max value in the array and that would be the worst possible answer, now we have to find a better Solution
        # Simplest way is trying every combination from last, but since we know answer is between 1 and max, we can use binary search
        r = max(piles)
        l = 1
        res = r
        while l<=r:
            mid = (l+r)//2
            hoursNeeded = self.calculateHours(piles, mid)
            # if hoursNeeded is greater then we have to increase m so move left to mid+1
            # if hoursNeeded is smaller then we can reduce the search more so we can shift right to mid-1
            if h<hoursNeeded:
                l = mid+1
            elif h>=hoursNeeded:
                res = min(res, mid)
                r = mid-1
        return res
            


    def calculateHours(self, piles, k):
        total = 0
        for pile in piles:
            total += math.ceil(pile/k)
        return total
        