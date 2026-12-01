class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        sol = []
        res = []
        visited = set()
        candidates.sort()
        def backtrack(i,current):
            if current == target:
                if tuple(sol) not in visited:
                    res.append(sol[:])
                    visited.add(tuple(sol))
                return
            if i>= len(candidates) or current+candidates[i]>target:
                return
            sol.append(candidates[i])
            backtrack(i+1,current+candidates[i])
            sol.pop()
            while i!= 0 and i+1 < len(candidates) and candidates[i] == candidates[i+1]:
                i+=1
            backtrack(i+1,current)
        backtrack(0,0)
        return res