import heapq
class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.kLargest: List[int] = self._preprocess(k,nums)
        self.k = k
    
    def _preprocess(self, k, nums):
        kLargest = sorted(nums, reverse=True)[:k]
        heapq.heapify(kLargest)
        return kLargest

    def add(self, val: int) -> int:
        if len(self.kLargest)<self.k:
            heapq.heappush(self.kLargest, val)
        elif val > self.kLargest[0]:
            heapq.heappushpop(self.kLargest, val)
        return self.kLargest[0]

        
