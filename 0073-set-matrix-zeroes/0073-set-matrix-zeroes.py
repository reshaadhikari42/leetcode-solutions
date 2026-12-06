class Solution:
    '''
    ok so we need to know what rows and columns need conversion
    we save such row and such colum and then we just go thru that.
    first pass we save the rows and col and then second loop we just go thru that
    use or because if r is 0 we go thru all cols for that r, if c is 0 we go thru all c of that r
    we are not using while loop so we don't go thru one by one, we just go through the matrix [r][c] as a while one by one and see if r and c is already there in sets and if it is, we change them.
    '''
    def setZeroes(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        rows, cols = len(matrix), len(matrix[0])
        row, col = set(), set()

        #initial pass to save all the 0 (r,c)
        for r in range(rows):
            for c in range(cols):
                if matrix[r][c] == 0:
                    row.add(r)
                    col.add(c)

        #now convert all those
        for r in range(rows):
            for c in range(cols):
                if r in row or c in col:  #use or so all r will be 0. all c will be zero
                    matrix[r][c] = 0
    
        