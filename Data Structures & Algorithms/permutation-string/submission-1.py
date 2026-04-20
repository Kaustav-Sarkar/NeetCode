class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        freq = {}
        for s in s1:
            if s not in freq:
                freq[s]=1
            else:
                freq[s]+=1
        l,r=0,0
        currFreq = defaultdict(int)
        while r<len(s2):
            while r<len(s2) and s2[r] in freq:
                currFreq[s2[r]]+=1
                while currFreq[s2[r]]>freq[s2[r]]:
                    currFreq[s2[l]]-=1
                    l+=1
                # print(currFreq, freq)
                if currFreq == freq:
                    return True
                r+=1
            currFreq = defaultdict(int)
            r+=1
            l = r
        return False