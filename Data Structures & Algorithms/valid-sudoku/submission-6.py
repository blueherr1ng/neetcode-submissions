class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        #make a hash table for each square
        #for each row
        #for each column
        #check for double inclusion
        #return false if invalidated
        #constnat space 
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        sqrs = [set() for _ in range(9)]

        for i in range(9):
            for j in range(9):
                val = board[i][j]
                if val == ".": continue
                if val in rows[i]: return False
                rows[i].add(val)

                if val in cols[j]: return False
                cols[j].add(val)

                r, c = i//3, j//3
                idx = r * 3 + c
                if val in sqrs[idx]: return False
                sqrs[idx].add(val)
        return True

        