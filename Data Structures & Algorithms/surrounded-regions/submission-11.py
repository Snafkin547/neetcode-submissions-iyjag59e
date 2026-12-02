class Solution:
    def solve(self, board: List[List[str]]) -> None:
        # reserve non-surrouonded cells (all 'o' adjacent from perimeter)
        # flip everything else
        if not board:
            return 

        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        ROWS, COLS = len(board), len(board[0])
        q = deque()

        for r in range(ROWS):
            if board[r][0] == "O":
                q.append((r, 0))
                board[r][0] = "R"

            if board[r][COLS - 1] == "O":
                q.append((r, COLS - 1))
                board[r][COLS - 1] = "R"

        for c in range(1, COLS - 1):
            if board[0][c] == "O":
                q.append((0, c))
                board[0][c] = "R"

            if board[ROWS - 1][c] == "O":
                q.append((ROWS - 1, c))
                board[ROWS - 1][c] = "R"

        while q:
            r, c = q.popleft()
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if nr in range(ROWS) and nc in range(COLS) and board[nr][nc] == "O":
                    q.append((nr, nc))
                    board[nr][nc] = "R"

        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == "O":
                    board[r][c] = "X"

        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == "R":
                    board[r][c] = "O"

