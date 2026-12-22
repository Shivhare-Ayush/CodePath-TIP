'''
U - we need to visit all nodes to declare an island, and finally end at the last point of the grid. 
M - DFS
P - I will first pick a start point for each island which is the first available land (1) then start a visited hashmap, with a search algorithm to traverse the whole island. Once it exits thats 1 island done and we start over from picking a new start point which is land and not in visited. Then we exit once we reach end of grid
I - 
R - 
E - only 0 or 1 so thats fine
'''


class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        visited = set()
        islands = 0

        def dfs( r: int, c: int) -> None:
            if (
                r < 0 or r >= len(grid) or
                c < 0 or c >= len(grid[0])        
                or 
                grid[r][c] == '0' or 
                (r, c) in visited
                ):
                return
            visited.add((r,c))
            dfs(r +1, c)
            dfs(r -1, c)
            dfs(r, c +1)
            dfs(r, c -1)


        for row in range(len(grid)):
            for col in range(len(grid[0])):
                position = grid[row][col]
                if position == '1' and (row, col) not in visited:
                    dfs(row, col)
                    islands += 1

        return islands


    
        