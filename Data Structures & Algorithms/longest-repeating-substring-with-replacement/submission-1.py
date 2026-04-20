class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # We keep the frequency of the string as a hashmap using 2 pointers
        # At any point the cost of replacement is r-l+1 - max freq element if this exceeds we move the left pointer
        l,r = 0,0
        # s = list(s)
        maxLen = 0
        hashmap = defaultdict(int)
        while r<len(s):
            hashmap[s[r]]+=1
            maxFreq = max(hashmap.values())
            while r-l+1 - maxFreq > k:
                hashmap[s[l]]-=1
                l+=1
                maxFreq = max(hashmap.values())
            maxLen = max(maxLen, r-l+1)
            r+=1
        return maxLen
