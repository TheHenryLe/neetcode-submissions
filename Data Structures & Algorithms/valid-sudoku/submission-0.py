class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        valid = True

        #organize rows dictionary
        rows = {}
        current_row = 0
        for row in board:
            temp = []
            for element in row:
                if element != '.':
                    temp += element
            rows[current_row] = temp
            current_row += 1
        
        #checks row condition
        for row, numbers in rows.items():
            if len(numbers) != len(set(numbers)):
                valid = False

        #organize column dictionary
        columns = {}
        for i in range(9):
            for j in range(9):
                if j not in columns:
                    columns[j] = []
                if board[i][j] != "." :
                    columns[j].append(board[i][j])

        #checks column condition
        for col, numbers in columns.items():
            if len(numbers) != len(set(numbers)):
                valid = False

        #organize squares dictionary
        squares = {}
        for r in range(9):
            for c in range(9):
                box = int(c/3) + 3*int(r/3)
                if box not in squares:
                    squares[box] = []
                if board[r][c] != "." :
                    squares[box].append(board[r][c])
        
        #checks squares condition
        for square, numbers in squares.items():
            if len(numbers) != len(set(numbers)):
                valid = False
        print(squares)

        return valid