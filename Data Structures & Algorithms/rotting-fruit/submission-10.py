class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        #bfs all 
        m = len(grid)
        n = len(grid[0])

        dirs = [(1,0), (0,1), (-1,0), (0,-1)]

        def get_nbors(v):
            x,y = v
            nbors = []
            for xd, yd in dirs:
                newx = x+xd
                newy = y+yd
                if not 0 <= newx < m or not 0 <= newy < n: continue
                if grid[newx][newy] != 1: continue
                nbors.append((newx,newy))
            return nbors

        def bfs(start):
            visited = set(start)
            dist = {}
            for t in start:
                dist[t] = 0
            queue = list(start)
            while len(queue) > 0:
                vert = queue.pop(0)
                nbors = get_nbors(vert)
                for n in nbors:
                    if n not in visited:
                        visited.add(n)
                        queue.append(n)
                        dist[n] = dist[vert]+1
            return dist

        initially_rotten = []
        initially_fresh = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 2:
                    initially_rotten.append((i,j))
                if grid[i][j] == 1:
                    initially_fresh +=1
        
        dists = bfs(initially_rotten)

        #did not visit enough 
        if len(dists) - len(initially_rotten) < initially_fresh: 
            return -1 
        if len(dists) == 0: return 0
        return max(dists.values())
                
