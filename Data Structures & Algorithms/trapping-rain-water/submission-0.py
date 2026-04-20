class Solution:
    def trap(self, height: List[int]) -> int:
        l = len(height)
        maxLeft = [0 for i in range(l)]
        maxRight = [0 for i in range(l)]
        maxWater = 0
        maxLeft[0] = height[0]
        maxRight[l-1] = height[l-1]
        for i in range(1, len(height)):
            maxLeft[i] = max(maxLeft[i-1], height[i])
            maxRight[l-i-1] = max(maxRight[l-i], height[l-i-1])
        for i in range(l):
            maxWater+= max(min(maxLeft[i], maxRight[i]) - height[i], 0)
        return maxWater