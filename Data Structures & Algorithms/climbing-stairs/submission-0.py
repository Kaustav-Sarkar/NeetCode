class Solution:
    def climbStairs(self, n: int) -> int:
        values = [1,1]
        if n == 1:
            return 1
        
        for i in range(2, n+1):
            values.append(values[i-1]+values[i-2])
        return values[n]