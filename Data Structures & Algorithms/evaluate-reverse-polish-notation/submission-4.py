class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for i in tokens:
            stack.append(i)

            if len(stack)>2 and i == "-" or i == "*" or i == "/" or i == "+":
                symbol = stack.pop()
                num2 = int(stack.pop())
                num1 = int(stack.pop())
                if symbol == "+":
                    val = num1+num2
                elif symbol == "*":
                    val = num1*num2
                elif symbol == "-":
                    val = num1-num2
                elif symbol == "/":
                    val = num1/num2
                stack.append(val)
        return int(stack[-1])
                