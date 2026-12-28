class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        #every row gets prefix summed
        m, n = len(matrix), len(matrix[0])
        self.prefix = [[0 for _ in range(n+1)] for _ in range(m+1)]
        for i in range(1,m+1):
            for j in range(1,n+1):
                self.prefix[i][j] = matrix[i-1][j-1]+self.prefix[i-1][j]+self.prefix[i][j-1]-self.prefix[i-1][j-1]

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        #row2col2 sum - row1col2 sum - row2col1 sum + row1col1 sum
        s = self.prefix[row2+1][col2+1]-self.prefix[row1][col2+1]-self.prefix[row2+1][col1]+self.prefix[row1][col1]
        return s



# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)

# 0 1 4     0 1 5   #query r1,c1, r2,c2
# 2 0 3     2 3 10  #should yield 10
# 1 5 2     3 9 18  #r2c2 - r1c1 ?