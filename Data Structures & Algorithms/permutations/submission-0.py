class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        sol = [[]]
        for i in nums:
            new_perm = []
            for s in sol:
                for p in range(len(s)+1):
                    s_copy = s[:]
                    s_copy.insert(p,i)
                    new_perm.append(s_copy)
            sol = new_perm
        return sol
