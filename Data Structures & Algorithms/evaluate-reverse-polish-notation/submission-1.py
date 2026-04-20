class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        evalStack = []
        for t in tokens:
            evalStack.append(t)
            if evalStack[-1] in ["+", "-", "*", "/"]:
                operand = evalStack.pop()
                s2 = evalStack.pop()
                s1 = evalStack.pop()
                if operand == "+":
                    evalStack.append(str(int(s1)+int(s2)))
                elif operand == "*":
                    evalStack.append(str(int(s1)*int(s2)))
                elif operand == "-":
                    evalStack.append(str(int(s1)-int(s2)))
                else:
                    evalStack.append(str(int(int(s1)/int(s2))))
        return int(evalStack[0])