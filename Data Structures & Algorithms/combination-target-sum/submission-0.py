class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        sol = []
        res = []

        def backtracking(i,total):
            if i>=len(nums) or total>=target:
                if total == target:
                    res.append(sol[:])
                return 
            backtracking(i+1,total)
            total+=nums[i]
            sol.append(nums[i])
            backtracking(i,total)
            total-=nums[i]
            sol.pop()
            total+=nums[i]
        backtracking(0,0)
        return res


