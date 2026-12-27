class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        bt = {}
        def dfs(opening, closing, curr):
            if opening == closing == 0:
                res.append("".join(curr))
                return
            if opening > 0:
                curr.append("(")
                dfs(opening - 1, closing + 1, curr)
                curr.pop()
            if closing > 0:
                curr.append(")")
                dfs(opening, closing - 1, curr)
                curr.pop()
        dfs(n, 0, [])
        return res
        