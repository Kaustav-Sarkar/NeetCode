class Solution:
    def isHappy(self, n: int) -> bool:
        visited = set()
        while n not in visited:
            visited.add(n)
            n = self.squareOfNumbers(n)
            if n==1:
                return True
        return False

    def squareOfNumbers(self, n):
        result = 0
        while n != 0:
            result+=(n%10)**2
            n//=10
        return result