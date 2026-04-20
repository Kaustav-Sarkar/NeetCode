import string
class Solution:

    def encode(self, strs: List[str]) -> str:
        finalString = ""
        for s in strs:
            finalString+=f"{s}\n"
        return finalString

    def decode(self, s: str) -> List[str]:
        words = s.split("\n")
        return words[:len(words)-1]
