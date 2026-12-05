class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        cache = set()

        # Checking rows 
        for i in range(0, len(board)):
            for j in range(0, len(board[0])):
                if board[i][j] == ".":
                    continue

                if board[i][j] in cache:
                    return False
                else:
                    cache.add(board[i][j])
            
            cache = set()
        
        # Checking columns
        for i in range(0, len(board)):
            for j in range(0, len(board[0])):
                if board[j][i] == ".":
                    continue

                if board[j][i] in cache:
                    return False
                else:
                    cache.add(board[j][i])
            
            cache = set()
        
        # Checking 3x3 sub-boxes of the grid

        for box_x in range(0, 3):
            for box_y in range(0, 3):
                for k in range(3*box_x, 3*box_x + 3):
                    for l in range(3*box_y, 3*box_y+3):
                        if board[k][l] == ".":
                            continue
                        
                        if board[k][l] in cache:
                            return False
                        else:
                            cache.add(board[k][l])
                
                cache = set()

        
        return True
        

