class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        # count fresh
        # append rottens
        # every turn move to fresh
        # mark 0 upon append to avoid duplicate
        fresh = 0
        ROWS, COLS = len(grid), len(grid[0])
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        q = deque([])
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    fresh += 1
                elif grid[r][c] == 2:
                    q.append((r, c))
                    grid[r][c] = 0
        time = 0
        while fresh and q:
            for _ in range(len(q)):
                r, c = q.popleft()
                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < ROWS and 0 <= nc < COLS and grid[nr][nc] == 1:
                        grid[nr][nc] = 0
                        q.append((nr, nc))
                        fresh -= 1
            time += 1
        return time if not fresh else -1
        