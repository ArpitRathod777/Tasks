import ast

def solve_sudoku(board):
    rows = [set() for _ in range(9)]
    cols = [set() for _ in range(9)]
    boxes = [set() for _ in range(9)]
    empty_positions = []

    for r in range(9):
        for c in range(9):
            val = board[r][c]
            if val == '.':
                empty_positions.append((r, c))
            else:
                rows[r].add(val)
                cols[c].add(val)
                boxes[(r // 3) * 3 + (c // 3)].add(val)

    def backtrack(i=0):
        if i == len(empty_positions):
            return True
        r, c = empty_positions[i]
        box = (r // 3) * 3 + (c // 3)
        for num in '123456789':
            if num not in rows[r] and num not in cols[c] and num not in boxes[box]:
                board[r][c] = num
                rows[r].add(num)
                cols[c].add(num)
                boxes[box].add(num)
                if backtrack(i+1):
                    return True
                board[r][c] = '.'
                rows[r].remove(num)
                cols[c].remove(num)
                boxes[box].remove(num)
        return False

    backtrack()

def print_board(board):
    for r in range(9):
        print(" ".join(board[r]))


if __name__ == "__main__":
    print("Paste the Sudoku board as a Python nested list (all in one line):")
    board_str = input()

    try:
        board = ast.literal_eval(board_str)
        if len(board) == 9 and all(len(row) == 9 for row in board):
            solve_sudoku(board)
            print("\nSolved Sudoku:")
            print_board(board)
        else:
            print("Error: Board must be 9x9.")
    except Exception as e:
        print("Invalid input! Please enter a valid 9x9 nested list.")
import ast

def solve_sudoku(board):
    rows = [set() for _ in range(9)]
    cols = [set() for _ in range(9)]
    boxes = [set() for _ in range(9)]
    empty_positions = []

    # Initialize sets and find empty cells
    for r in range(9):
        for c in range(9):
            val = board[r][c]
            if val == '.':
                empty_positions.append((r, c))
            else:
                rows[r].add(val)
                cols[c].add(val)
                boxes[(r // 3) * 3 + (c // 3)].add(val)

    def backtrack(i=0):
        if i == len(empty_positions):
            return True
        r, c = empty_positions[i]
        box = (r // 3) * 3 + (c // 3)
        for num in '123456789':
            if num not in rows[r] and num not in cols[c] and num not in boxes[box]:
                board[r][c] = num
                rows[r].add(num)
                cols[c].add(num)
                boxes[box].add(num)
                if backtrack(i + 1):
                    return True
                # Backtrack
                board[r][c] = '.'
                rows[r].remove(num)
                cols[c].remove(num)
                boxes[box].remove(num)
        return False

    backtrack()

def print_board(board):
    print("\nSolved Sudoku:")
    for row in board:
        print(" ".join(row))

if __name__ == "__main__":
    print("Paste your Sudoku board as a Python nested list, e.g.:")
    print('[["5","3",".",".","7",".",".",".","."],["6",".",".","1","9","5",".",".","."],[".","9","8",".",".",".",".","6","."],["8",".",".",".","6",".",".",".","3"],["4",".",".","8",".","3",".",".","1"],["7",".",".",".","2",".",".",".","6"],[".","6",".",".",".",".","2","8","."],[".",".",".","4","1","9",".",".","5"],[".",".",".",".","8",".",".","7","9"]]')
    
    board_input = input("Enter board: ")

    try:
        board = ast.literal_eval(board_input)
        if len(board) == 9 and all(len(row) == 9 for row in board):
            solve_sudoku(board)
            print_board(board)
        else:
            print("Error: The board must be 9 rows with 9 columns each.")
    except Exception:
        print("Invalid input! Please paste the board exactly as a Python nested list.")
