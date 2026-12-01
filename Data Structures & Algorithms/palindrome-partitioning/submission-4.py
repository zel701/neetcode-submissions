class Solution:
    def partition(self, s: str) -> List[List[str]]:
        sol = []
        res = []
        def backtrack(idx):
            if idx==len(s):
                res.append(sol[:])
                return
            for i in range(idx,len(s)):
                current = s[idx:i+1]
                if current == current[::-1]:
                    sol.append(current)
                    backtrack(i+1)
                    sol.pop()
        backtrack(0)
        return res