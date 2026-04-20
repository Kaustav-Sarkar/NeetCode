from collections import deque

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        # 2 approaches, one with heap, one with monotonic stack (decreasing)
        candidates = deque()
        answer = []
        l,r = 0, 0
        while r<l+k:
            while len(candidates)>0 and nums[candidates[-1]]<nums[r]:
                candidates.pop()
            candidates.append(r)
            r+=1
        l+=1
        answer.append(nums[candidates[0]])
        while r < len(nums):
            while len(candidates)>0 and candidates[0]<l:
                candidates.popleft()
            while len(candidates)>0 and nums[candidates[-1]]<=nums[r]:
                candidates.pop()
            candidates.append(r)
            answer.append(nums[candidates[0]])
            l+=1
            r+=1
        return answer
        