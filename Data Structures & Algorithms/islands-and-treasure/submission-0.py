class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        rows = len(grid)
        cols = len(grid[0])
        directions = [[1,0],[0,1],[0,-1],[-1,0]]
        q = deque()

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0:
                    q.append((r, c))

        while q:
            row, col = q.popleft()
            for d in directions:
                newR = row + d[0]
                newC = col + d[1]
                if newR in range(rows) and newC in range(cols) and grid[newR][newC] == 2147483647:
                    q.append((newR, newC))
                    grid[newR][newC] = grid[row][col] + 1



        
