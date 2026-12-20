class NumMatrix:
    '''
same as prefix sum but here we use prefix matrix
but the prefix logic is not the same. here matrix[i][j] = sum of that row upto that number and sum of col up to that number
PS[i][j] = matrix[i][j] + PS[i-1][j] + PS[i][j-1] - PS[i-1][j-1]
ofc check boundaries
'''
    def __init__(self, matrix: list[list[int]]):
        row = len(matrix)
        col = len(matrix[0])
        self.PS = [[0]*col for _ in range(row)]
        #first row
        self.PS[0][0] = matrix[0][0]
        for i in range(1,col):
            self.PS[0][i] = matrix[0][i] + self.PS[0][i-1]
        #first col
        for i in range(1, row):
            self.PS[i][0] = matrix[i][0] + self.PS[i-1][0]
            
        #rest of the matrix
        for r in range(1, row):
            for c in range(1, col):
                self.PS[r][c] = matrix[r][c] + self.PS[r-1][c] + self.PS[r][c-1] - self.PS[r-1][c-1] #add top, left and subtract topleft cause its counted twice

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        #for non edge cases first
        total = self.PS[row2][col2]
        left = self.PS[row2][col1-1] if col1 - 1 >= 0 else 0 #left delete
        up = self.PS[row1-1][col2] if row1-1 >= 0 else 0
        topLeft = self.PS[row1-1][col1-1] if row1-1 >=0 and col1-1 >=0 else 0
        finalPrefixSum = total - up - left + topLeft
        return finalPrefixSum


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)