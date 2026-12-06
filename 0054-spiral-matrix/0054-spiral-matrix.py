class Solution:
    '''
start with (0,0) go right i.e c +=1 until c < cols
then go down r += 1 until r < rows
then go left c -= 1 until c > 0
then go up r -= 1 until r > 0 not 0 limit. we need to set limit
we need limit for left, right, up down, and then go to these four directions: right, down, left, up.
so we need limits for all these. and then reset the limit as well
'''
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        rows, cols = len(matrix), len(matrix[0])
        uplimit, rightlimit, downlimit, leftlimit = 0, cols, rows, -1

        r,c = 0,-1
        res = []
        while len(res) != (rows * cols):
            c+= 1
            while len(res) != (rows * cols) and c < rightlimit: #need to add this check else the inner loop never exits
                res.append(matrix[r][c])
                c += 1
            c -= 1 #bc when the loop exits, this goes out of bounds
            rightlimit -= 1 #for spiral

            r += 1  # we alr added (0,3) so now we add +1 to row. we do this once first
            while len(res) != (rows * cols) and r < downlimit:
                res.append(matrix[r][c])
                r+= 1
            r -= 1 #bc when the loop exits, this goes out of bounds
            downlimit -= 1 #for spiral

            c -= 1  # we already added (3,3) so going to col 2
            while len(res) != (rows * cols) and c > leftlimit:
                res.append(matrix[r][c])
                c -= 1
            c += 1 #to prevent out of bounds
            leftlimit += 1 #for spiral

            r -= 1
            while len(res) != (rows * cols) and r > uplimit:
                res.append(matrix[r][c])
                r-= 1
            r += 1
            uplimit += 1

        return res

        #main logic was to check for len(res) every loop