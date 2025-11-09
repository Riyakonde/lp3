def print_solution(board):
    for row in board:
        print("".join("Q" if x==1 else " _ " for x in row))
    print()

def is_safe(board, row, col, N):
    # Check column
    for i in range(row):
        if board[i][col] == 1:
            return False
    
    # Check upper left diagonal
    for i, j in zip(range(row-1, -1, -1), range(col-1, -1, -1)):
        if board[i][j] == 1:
            return False
    
    # Check upper right diagonal
    for i, j in zip(range(row-1, -1, -1), range(col+1, N)):
        if board[i][j] == 1:
            return False

    return True

def solve_nq_util(board, row, N):
    if row >= N:
        return True
    
    for col in range(N):
        if is_safe(board, row, col, N):
            board[row][col] = 1
            
            if solve_nq_util(board, row+1, N):
                return True
            
            # backtrack
            board[row][col] = 0
    return False

def solve_nq():
    N = int(input("Enter number of grid: "))
    board = [[0]*N for _ in range(N)]
    
    row = int(input("Enter row: "))
    col = int(input("Enter col: "))
    
    board[row][col] = 1
    
    if not solve_nq_util(board, row+1, N):
        print("No solution exists")
    else:
        print("Final solution:")
        print_solution(board)

solve_nq()
