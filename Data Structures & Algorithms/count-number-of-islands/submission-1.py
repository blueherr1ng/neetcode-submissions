class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if len(grid)==0: return 0
        m = len(grid)
        n = len(grid[0])
        dirs = [(0,1),(1,0),(0,-1),(-1,0)]
        def get_nbors(v):
            x,y = v
            nbors = []
            for xd, yd in dirs:
                newx = x+xd
                newy = y+yd
                if not 0 <= newx < m or not 0 <= newy < n: continue
                if grid[newx][newy] == "0": continue
                nbors.append((newx,newy))
            return nbors
        visited = [[False for _ in range(n)] for _ in range(m)]
        count = 0
        def dfs(v):
            x,y = v
            if visited[x][y]: return
            visited[x][y] = True
            
            nbors = get_nbors(v)
            for nx, ny in nbors:
                if visited[nx][ny]: continue
                dfs((nx,ny))
        for i in range(m):
            for j in range(n):
                if visited[i][j]: continue
                if grid[i][j] == "0": continue
                dfs((i,j))
                count+=1
        return count
