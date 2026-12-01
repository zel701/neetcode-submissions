class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        sol = []
        visited = set()
        def backtrack():
            
            if len(sol) == len(nums):
                
                res.append(sol[:])
                return
            for i in nums:
                if i in visited:
                    continue
                sol.append(i)
                visited.add(i)
                backtrack()
                sol.pop()
                visited.remove(i)
        backtrack()
        return res