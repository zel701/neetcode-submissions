class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        mapping = {"2":["a","b","c"],"3":["d","e","f"],"4":["g","h","i"],"5":["j","k","l"],"6":["m","n","o"],"7":["p","q","r","s"],"8":["t","u","v"],"9":["w","x","y","z"]}
        sol = []
        res = []
        if len(digits) == 0:
            return []
        def backtrack(i):
            if i>= len(digits):
                res.append(sol[:])
                return
            for l in mapping[digits[i]]:
                sol.append(l)
                backtrack(i+1)
                sol.pop()
        backtrack(0)
        for i in range(len(res)):
            res[i] = "".join(res[i])
        return res
