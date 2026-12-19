class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        pre = [0] * n
        suf = [0] * n
        
        fwd = bwd = 1
        for i in range(n):
            pre[i] = fwd
            suf[n - 1 - i] = bwd
            fwd *= nums[i]
            bwd *= nums[n - i - 1]
        res = []
        for i in range(n):
            res.append(pre[i] * suf[i])

        return res