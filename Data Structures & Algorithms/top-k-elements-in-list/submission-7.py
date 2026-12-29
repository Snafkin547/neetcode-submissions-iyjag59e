class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        mem = defaultdict(int)
        for n in nums:
            mem[n] += 1
        freq = [[] for i in range(len(nums) + 1)]
        for key, cnt in mem.items():
            freq[cnt].append(key)

        res = []
        
        for i in range(len(freq) - 1, 0, -1):
            for n in freq[i]:
                res.append(n)
                if len(res) == k:
                    return res
