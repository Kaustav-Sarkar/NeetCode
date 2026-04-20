class Solution:
    def isValid(self, s: str) -> bool:
        # if (, [, { come add them to list if closing comes, pop the last element and compare if its the correct pair
        validStack = []
        openBrackets = ["(", "[", "{"]
        closeBrackets = [")", "]", "}"]
        for i in s:
            if i in openBrackets:
                validStack.append(i)
            else:
                if len(validStack) ==0:
                    return False
                ele = validStack.pop()
                if ele not in openBrackets:
                    return False
                if i == ")" and ele != "(":
                    return False
                if i == "]" and ele != "[":
                    return False
                if i == "}" and ele != "{":
                    return False
        if len(validStack)==0:
            return True
        return False

        