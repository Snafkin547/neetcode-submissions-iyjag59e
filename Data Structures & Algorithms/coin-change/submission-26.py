class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        n = len(coins)
        bt = [1e23] * (amount + 1)
        bt[0] = 0
        for i in range(min(coins), amount + 1):
            for c in coins:
                if i - c >= 0 and bt[i - c] != 1e23:
                    bt[i] = min(bt[i], 1 + bt[i - c])
        return -1 if bt[-1] == 1e23 else bt[-1]


