class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        step = 0
        for clo in range (0, 9, 3):
            for k in range (3):
                rowCheck = []
                for z in range(9):
                    if board[clo+k][z] != ".":                    
                        if board[clo+k][z] in rowCheck:
                            return False
                        else:
                            rowCheck.append(board[clo+k][z])
            for row in range (0, 9, 3):
                recordB = []
                for j in range (3):
                    step = row+3
                    print ("(row, step): ", row, step)
                    for i in range (row, step):
                        cloRecord = []
                        for z in range (9):
                            if board[z][i] != ".":
                                if board[z][i] in cloRecord:
                                    return False
                                else:
                                    cloRecord.append(board[z][i])
                        if board[clo+j][i] != ".":
                            if board[clo+j][i] in recordB:
                                print ("hit: ", board[clo+j][i], "hit: ", recordB)
                                return False
                            else:
                                recordB.append(board[clo+j][i])
                    
        
        return True

[".",".",".",".","5",".",".","1","."],
[".","4",".","3",".",".",".",".","."],
[".",".",".",".",".","3",".",".","1"],
["8",".",".",".",".",".",".","2","."],
[".",".","2",".","7",".",".",".","."],
[".","1","5",".",".",".",".",".","."],
[".",".",".",".",".","2",".",".","."],
[".","2",".","9",".",".",".",".","."],
[".",".","4",".",".",".",".",".","."]