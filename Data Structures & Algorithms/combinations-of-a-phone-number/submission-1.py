class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        mapping = {"2":["a","b","c"],"3":["d","e","f"],"4":["g","h","i"],"5":["j","k","l"],"6":["m","n","o"],"7":["p","q","r","s"],"8":["t","u","v"],"9":["w","x","y","z"]}
        if len(digits) == 0:
            return []
        res = [[]]
        for i in digits:
            current = []
            for j in mapping[i]:
                for k in res:
                    k_copy = k.copy()
                    k_copy.append(j)
                    current.append(k_copy)
            res = current
        ans = []
        for i in res:
            final = ans.append("".join(i))
       
        return ans
