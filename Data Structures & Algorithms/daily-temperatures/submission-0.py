class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        res = [0]*len(temperatures)
        for i in range(len(temperatures)):
            while stack and stack[-1][1] <temperatures[i]:
                current = stack.pop()
                res[current[0]] = i - current[0]
            stack.append((i,temperatures[i]))
        return res