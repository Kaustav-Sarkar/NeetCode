class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        indexMap = {}
        for i,value in enumerate(nums):
            remaining = target - value
            if remaining in indexMap :
                return [indexMap[remaining], i]
            if value not in indexMap:
                indexMap[value] = i
            
        return []