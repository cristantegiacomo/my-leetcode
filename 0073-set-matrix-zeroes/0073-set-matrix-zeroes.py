class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        rows, cols = len(matrix), len(matrix[0])
        x = matrix[0][0] # prima colonna
        y = False # tiene traccia della prima riga se va riempita di zeri

        for r in range(rows):
            for c in range(cols):
                if c == 0 or r == 0:
                    if matrix[0][c] == 0:
                        y = True
                    if matrix[r][0] == 0:
                        x = 0
                elif c > 0 and r > 0 and matrix[r][c] == 0:
                    matrix[0][c] = 0
                    matrix[r][0] = 0
        

        for r in range(1,rows):
            for c in range(1,cols):
                if matrix[0][c] == 0 or matrix[r][0] == 0:
                    matrix[r][c] = 0

        for c in range(cols):
            if y:
                matrix[0][c] = 0
        
        for r in range(rows):
            if x == 0:
                matrix[r][0] = 0

