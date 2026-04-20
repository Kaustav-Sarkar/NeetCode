class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)
        maxLen = 1
        for i in nums:
            if i+1 in numSet and i-1 not in numSet:
                count = 1
                counter = i
                while counter+1 in numSet:
                    count+=1
                    counter+=1
                maxLen = max(maxLen, count)
        return min(maxLen, len(nums))
