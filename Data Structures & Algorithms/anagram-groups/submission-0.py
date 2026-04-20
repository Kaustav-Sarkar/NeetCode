from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # keep an array of 0-25 with 0 = a and 26 = z
        # use this array as index and the value as the list of words
        result = defaultdict(list)
        for word in strs:
            key = [0 for i in range(26)]
            for w in word:
                key[ord(w)-ord("a")]+=1
            result[str(key)].append(word)
        return list(result.values())

        