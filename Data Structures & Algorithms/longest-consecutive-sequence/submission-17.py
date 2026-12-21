class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        mp = {}
        res = 0
        for n in nums:
            mp[n] = False

        for n in nums:
            k = n
            if mp[n]:
                continue
            while k - 1 in mp:
                k -= 1
            count = 0
            while k in mp and mp[k] == False:
                count += 1
                mp[k] = True
                k += 1
            res = max(count, res)
        return res

        