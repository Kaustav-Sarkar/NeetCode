class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # Maintain a set of all values
        # As soon as you see a value in the set, move the left pointer till you can add the new element again
        maxLen = 0
        visited = set()
        l,r = 0,0
        while r<len(s):
            if s[r] in visited:
                while s[l]!= s[r]:
                    visited.remove(s[l])
                    l+=1
                visited.remove(s[l])
                l+=1
            visited.add(s[r])
            maxLen = max(maxLen, len(visited))
            r+=1
        return maxLen