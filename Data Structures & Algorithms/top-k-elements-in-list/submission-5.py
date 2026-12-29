class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        mem = defaultdict(int)
        for n in nums:
            mem[n] += 1
        return sorted(mem.keys(), key=mem.get, reverse=True)[:k]