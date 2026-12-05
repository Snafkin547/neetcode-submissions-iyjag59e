class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        memo = defaultdict(int)
        
        def dfs(idx, balance):
            res = 1e23
            if balance == 0:
                return 0
            if balance < 0:
                return 1e23
            if balance in memo:
                return memo[balance]
            
            for coin in coins:
                res = min(res, 1 + dfs(idx + 1, balance - coin))
            memo[balance] = res
            return res
        ans = dfs(0, amount)
        return -1 if ans == 1e23 else ans

