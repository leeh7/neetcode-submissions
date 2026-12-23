class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid:
            return 0
        
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        num_islands = 0
        
        def bfs(i, j):
            queue = collections.deque([(i, j)])
            while queue:
                x, y = queue.popleft()
                if x in range(len(grid)) and y in range(len(grid[0])) and grid[x][y] == '1':
                    grid[x][y] = '0'  # mark as visited
                    for dx, dy in directions:
                        queue.append((x + dx, y + dy))

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == '1' :
                    bfs(i,j)
                    num_islands += 1
        
        return num_islands