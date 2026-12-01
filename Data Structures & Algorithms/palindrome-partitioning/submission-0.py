class Solution:
    def partition(self, s: str) -> List[List[str]]:
        sol = []
        res = []
        def check(s):
            left = 0
            right = len(s)-1
            while left<=right:
                if s[left]!=s[right]:
                    return False
                else:
                    left+=1
                    right-=1
            return True
        def backtrack(idx,current):
            if idx>=len(s):
                if "".join(sol) == s:
                    res.append(sol[:])
                return
            current = current+s[idx]
            backtrack(idx+1,current)
            if check(current):
                sol.append(current)
                current = ""
                backtrack(idx+1,current)
                sol.pop()
        backtrack(0,"")
        return res