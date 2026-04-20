import heapq
from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        result = []
        freqDict = defaultdict(int)
        for i in nums:
            freqDict[i]+=1
        reverseMap = [[] for i in range(len(nums))]
        for key, value in freqDict.items():
            reverseMap[value-1].append(key)
        reverseMap.reverse()
        counter = 0
        while(counter<k):
            for values in reverseMap:
                for value in values:
                    if counter == k:
                        return result
                    result.append(value)
                    counter+=1
        return result
                    


