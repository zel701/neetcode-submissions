class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        sol = [""]
        seen = set()
        for i in range(n):
            perm = []
            for s in sol:
                for j in range(len(s)+1):
                    new_s = s[:]
                    new_s = new_s[:j]+"()"+new_s[j:]
                    if new_s not in seen:
                        seen.add(new_s)
                        perm.append(new_s)
                sol = perm 
        return sol