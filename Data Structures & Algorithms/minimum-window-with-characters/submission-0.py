class Solution:
    def minWindow(self, s: str, t: str) -> str:
        # We maintain a value need and have, we expand, final the right pointer till have == need
        # Once we satisfy the condition we move the left pointer till the window is invalid
        # Instead of comparing each element of the hashmap, we only update the value of have and
        # need when a boundary condition occurs
        freq = defaultdict(int)
        for i in t:
            freq[i]+=1
        currFreq = defaultdict(int)
        need = len(freq.keys())
        have = 0
        l,r = 0,0
        finalAns = ""
        finalLen = float("inf")
        while r<len(s):
            currFreq[s[r]]+=1
            if s[r] in freq and currFreq[s[r]] == freq[s[r]]:
                have+=1
            while l<len(s) and have == need:
                if r-l+1<finalLen:
                    finalAns = s[l:r+1]
                    finalLen = len(finalAns)
                currFreq[s[l]]-=1
                if s[l] in freq and currFreq[s[l]] < freq[s[l]]:
                    have-=1
                l+=1
            r+=1
        return finalAns
