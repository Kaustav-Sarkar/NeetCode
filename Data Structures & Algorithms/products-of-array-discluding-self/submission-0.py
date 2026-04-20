class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        preVal = [1 for i in range(len(nums))]
        for i in range(1, len(nums)):
            preVal[i] = preVal[i-1]*nums[i-1]
        postVal = 1
        for i in range(len(nums)-1, -1, -1):
            preVal[i]*=postVal
            postVal*=nums[i]
        return preVal

