class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid:
            return 0

        visited = set()
        count = 0
        rows, cols = len(grid), len(grid[0])

        def bfs(i, j):
            queue = deque([(i, j)])
            # queue.append((i, j))
            visited.add((i, j))
            while queue:
                x, y = queue.popleft()
                for dx, dy in [(-1,0), (1,0), (0,-1), (0,1)]:
                    nx, ny = x + dx, y + dy
                    if (0 <= nx < rows and 0 <= ny < cols and
                        grid[nx][ny] == '1' and (nx, ny) not in visited):
                        visited.add((nx, ny))
                        queue.append((nx, ny))

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == '1' and (i, j) not in visited:
                    bfs(i, j)
                    count += 1
        return count