class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        if len(matrix)==0: return False
        n = len(matrix)
        m = len(matrix[0])
        lo, hi = 0, m*n-1
        while lo <= hi:
            mid = lo + (hi-lo)//2
            r, c = mid // m, mid % m
            val = matrix[r][c]
            if target == val: return True
            elif target < val: hi = mid - 1
            else: lo = mid + 1
        return False