class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        row = len(grid)
        col = len(grid[0])

        visited = [[0 for i in range(col)] for r in range(row)]
        area = 0
        def bfs(r: int, c: int) -> int:
            q = collections.deque()
            q.append((r, c))
            count = 1
            visited[r][c] = 1
            directions = [[1,0],[-1,0],[0,1],[0,-1]]
            while q:
                currR, currC = q.popleft()
                for newR, newC in directions:
                    NR = newR + currR
                    NC = newC + currC
                    if NR in range(row) and NC in range(col) and visited[NR][NC] == 0 and grid[NR][NC] == 1:
                        q.append((NR, NC))
                        visited[NR][NC] = 1
                        count += 1
            return count


        for r in range(row):
            for c in range(col):
                if grid[r][c] == 1:
                    area = max(bfs(r, c), area)
        return area
        
        