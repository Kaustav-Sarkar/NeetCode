class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for row in range(len(board)):
            cache = set()
            for col in range(len(board[0])):
                if board[row][col] in cache:
                    return False
                if board[row][col] != ".":
                    cache.add(board[row][col])
        for col in range(len(board[0])):
            cache = set()
            for row in range(len(board)):
                if board[row][col] in cache:
                    return False
                if board[row][col] != ".":
                    cache.add(board[row][col])
        rowStarts = (0,3,6)
        colStarts = (0,3,6)
        for r in rowStarts:
            for c in colStarts:
                if not self.matrixCheck(board,r,c):
                    return False
        return True

    def matrixCheck(self, board, r,c):
        cacheMatrix = set()
        for i in range(3):
            for j in range(3):
                if board[r+i][c+j] in cacheMatrix:
                    return False
                if board[r+i][c+j] !=".":
                    cacheMatrix.add(board[r+i][c+j])
                
        return True           

