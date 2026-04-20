import heapq

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        # 2 approaches, one with heap, one with monotonic stack (decreasing)
        answer = []
        candidates = [(-val,i) for i,val in enumerate(nums[0:k])]
        heapq.heapify(candidates)
        answer.append(-candidates[0][0])
        l,r = 1,k        
        while r < len(nums):
            heapq.heappush(candidates, (-nums[r], r))
            while candidates[0][1]<l:
                heapq.heappop(candidates)
            answer.append(-candidates[0][0])
            l+=1
            r+=1
        return answer