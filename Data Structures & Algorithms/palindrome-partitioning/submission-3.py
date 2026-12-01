class Solution:
    def partition(self, s: str) -> List[List[str]]:
        sol = []
        res = []
        def backtrack(idx,current):
            if idx>=len(s):
                if current == "":
                    res.append(sol[:])
                return
            current = current+s[idx]
            backtrack(idx+1,current)
            if current == current[::-1]:
                sol.append(current)
                current = ""
                backtrack(idx+1,current)
                sol.pop()
        backtrack(0,"")
        return res