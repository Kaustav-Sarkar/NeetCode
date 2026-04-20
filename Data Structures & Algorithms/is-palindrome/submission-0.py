import string
class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        s = s.strip()
        cleanedString = []
        for i in s:
            if i in string.ascii_letters or i in string.digits:
                cleanedString.append(i)            
        l,r = 0, len(cleanedString)-1
        while l<=r:
            if cleanedString[l]!=cleanedString[r]:
                return False
            r-=1
            l+=1
        return True
        