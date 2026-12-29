class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        mem = defaultdict(int)
        for n in nums:
            mem[n] += 1
        
        arr = [(-v, key) for key, v in mem.items()]
        heapq.heapify(arr)
        res = []
        
        for _ in range(k):
            _, key = heapq.heappop(arr)
            res.append(key)
        return res