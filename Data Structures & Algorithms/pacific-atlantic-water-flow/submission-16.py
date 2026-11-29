class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        # work from pac to higher or equa, mark True
        # work from atl to higher or equa, append all True if higher or equal
        ROWS, COLS = len(heights), len(heights[0])
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        pac_reachable = [[False] * COLS for _ in range(ROWS)]
        atl_reachable = [[False] * COLS for _ in range(ROWS)]

        pac = deque([])
        atl = deque([])

        for r in range(ROWS):
            pac.append((r, 0))
            atl.append((r, COLS - 1))
            pac_reachable[r][0] = True
            atl_reachable[r][COLS - 1] = True
        
        for c in range(COLS):
            pac.append((0, c))
            atl.append((ROWS - 1, c))
            pac_reachable[0][c] = True
            atl_reachable[ROWS - 1][c] = True
        
        # mark true for all reachable to Pacific
        while pac:
            r, c = pac.popleft()
            for dr, dc in directions:
                nr, nc = dr + r, dc + c
                if nr in range(ROWS) and nc in range(COLS) and pac_reachable[nr][nc] == False and heights[r][c] <= heights[nr][nc]:
                    pac_reachable[nr][nc] = True
                    pac.append((nr, nc))

        # appendall reachable to Atlantic 
        while atl:
            r, c = atl.popleft()
            for dr, dc in directions:
                nr, nc = dr + r, dc + c
                if nr in range(ROWS) and nc in range(COLS) and atl_reachable[nr][nc] == False and heights[r][c] <= heights[nr][nc]:
                    atl_reachable[nr][nc] = True
                    atl.append((nr, nc))
        res = []
        # create returnable list
        for r in range(ROWS):
            for c in range(COLS):
                if atl_reachable[r][c] and pac_reachable[r][c]:
                    res.append([r, c])
        return res
