class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        idx = 0 
        while idx<len(s):
            stack.append(s[idx])
            if len(stack)>1:
                if stack[-1] == "]" and stack[-2] == "[":
                    stack.pop()
                    stack.pop()
                elif stack[-1] == "}" and stack[-2] == "{":
                    stack.pop()
                    stack.pop()
                elif stack[-1] == ")" and stack[-2] == "(":
                    stack.pop()
                    stack.pop()
            idx+=1
        return len(stack) == 0