class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        # no dup
        # mechanism to avoid same set with same num
        # choose or completelu skip
        n = len(nums)
        nums.sort()
        res = []

        def dfs(i, curr):
            if i == n:
                res.append(curr[::])
                return
            # pick
            curr.append(nums[i])
            dfs(i + 1, curr)
            curr.pop()

            # skip
            i += 1
            while i < n and nums[i - 1] == nums[i]:
                i += 1
            dfs(i, curr)
            
        dfs(0, [])
        return res


        