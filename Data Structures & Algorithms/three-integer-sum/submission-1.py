class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        finalList = set()
        for idx, val in enumerate(nums):
            target = 0-val
            candidates = self.twoSum(nums, target, idx) 
            if len(candidates)>0:
                for c in candidates:
                    c.append(val)
                    finalList.add(tuple(sorted(c)))
        return list(finalList)
    
    def twoSum(self, nums, target, idx) -> List[List[int]]:
        l = 0
        r = len(nums)-1
        finalList = []
        while(l<r):
            if nums[l]+nums[r]==target and l !=idx and r!=idx:
                finalList.append([nums[l], nums[r]])
                l+=1
                r-=1
            elif nums[l]+nums[r]>target:
                r-=1
            else:
                l+=1
        return finalList
            
