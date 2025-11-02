Sudoku Solver

A Python-based Sudoku solver using backtracking with MRV (Minimum Remaining Values) heuristic for faster solving. Reads a Sudoku puzzle from a text file, solves it, and writes the solution to an output file with optional time measurement.

Features

Solves standard 9x9 Sudoku puzzles.

Uses MRV heuristic to choose the next empty cell with fewest valid options → faster than naive backtracking.

Outputs a formatted grid with 3x3 subgrids separated for readability.

Records the time taken to solve the puzzle.

Easy to extend for GUI or visualization.

Usage

Prepare input file (test_case.txt) with 9 lines of digits (0 for empty cells), e.g.:

450000089
609840300
087005604
100000970
003571268
028069015
000000040
090700802
230450796


Run the solver:

python sudoku_solver.py


Check output: output.txt will contain the solved grid and time taken.

File Structure

sudoku_solver.py → main solver script

test_case5.txt → sample input puzzle

output.txt → solution output

Example Output
7 2 4 | 8 5 6 | 3 1 9 
3 1 8 | 4 9 7 | 2 5 6 
9 6 5 | 2 3 1 | 8 7 4 
- - - - - - - - - -
8 7 9 | 5 1 2 | 6 4 3 
2 4 6 | 7 8 3 | 1 9 5 
1 5 3 | 6 4 9 | 7 8 2 
- - - - - - - - - -
4 3 7 | 9 2 8 | 5 6 1 
5 8 2 | 1 6 4 | 9 3 7 
6 9 1 | 3 7 5 | 4 2 8 
Time: 0.123456 seconds

Requirements

Python 3.x

Notes

Designed to be modular and extendable for GUI or web-based visualization.

MRV heuristic improves solving speed significantly for harder puzzles.