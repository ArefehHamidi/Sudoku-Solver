import time

GRID_SIZE = 9

# -----------------------------
# Sudoku Solver Utilities
# -----------------------------
def is_valid(grid, row, col, num):
    """Check if num can be placed at grid[row][col]."""
    # Check row and column
    for i in range(GRID_SIZE):
        if grid[row][i] == num or grid[i][col] == num:
            return False
    # Check 3x3 subgrid
    sub_row, sub_col = 3 * (row // 3), 3 * (col // 3)
    for i in range(3):
        for j in range(3):
            if grid[sub_row + i][sub_col + j] == num:
                return False
    return True

def find_empty_with_fewest_options(grid):
    """Find the empty cell with the fewest valid options (MRV heuristic)."""
    min_options = 10
    target_cell = None
    for r in range(GRID_SIZE):
        for c in range(GRID_SIZE):
            if grid[r][c] == 0:
                options = sum(is_valid(grid, r, c, n) for n in range(1, 10))
                if options < min_options:
                    min_options = options
                    target_cell = (r, c)
    return target_cell

def solve_sudoku(grid):
    """Solve Sudoku using backtracking with MRV heuristic."""
    empty = find_empty_with_fewest_options(grid)
    if not empty:
        return True  # Solved
    row, col = empty
    for num in range(1, 10):
        if is_valid(grid, row, col, num):
            grid[row][col] = num
            if solve_sudoku(grid):
                return True
            grid[row][col] = 0
    return False

# -----------------------------
# File Handling
# -----------------------------
def read_grid(filename):
    """Read Sudoku grid from a file."""
    try:
        with open(filename, 'r') as f:
            return [[int(x) for x in line.strip()] for line in f]
    except FileNotFoundError:
        print("Input file not found.")
        exit(1)
    except ValueError:
        print("Input file has invalid format.")
        exit(1)

def write_grid(filename, grid, time_taken=None):
    """Write solved Sudoku to a file with optional time."""
    with open(filename, 'w') as f:
        for i in range(9):
            if i % 3 == 0 and i != 0:
                f.write("- - - - - - - - - -\n")
            for j in range(9):
                if j % 3 == 0 and j != 0:
                    f.write("| ")
                f.write(str(grid[i][j]) + " ")
            f.write("\n")
        if time_taken is not None:
            f.write(f"\nTime: {time_taken:.6f} seconds\n")

# -----------------------------
# Main
# -----------------------------
if __name__ == "__main__":
    grid = read_grid('test_case5.txt')

    start_time = time.time()
    if solve_sudoku(grid):
        end_time = time.time()
        write_grid('output.txt', grid, end_time - start_time)
        print(f"Sudoku solved in {end_time - start_time:.6f} seconds.")
    else:
        write_grid('output.txt', grid)
        print("No solution exists.")
