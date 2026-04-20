class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        digits.reverse()
        carry = 1
        for i, value in enumerate(digits):
            if value + carry > 9:
                carry = 1
                value = (value+carry)%10
                digits[i]=value
            else:
                value = value + carry
                carry = 0
                digits[i]=value
                break
        if carry == 1:
            digits.append(1)
        digits.reverse()
        return digits