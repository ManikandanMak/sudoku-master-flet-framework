import random
import copy
import time

class SudokuLogic:
    def __init__(self):
        # 0 represents empty cells
        self.board = [[0 for _ in range(9)] for _ in range(9)]
        self.solution = [[0 for _ in range(9)] for _ in range(9)]
        self.difficulty_levels = {
            "Easy": 35,   # numbers to remove
            "Medium": 45,
            "Hard": 55
        }

    def is_valid(self, board, row, col, num):
        """Check if placing num at (row, col) is valid."""
        # Check row
        for x in range(9):
            if board[row][x] == num:
                return False
                
        # Check col
        for x in range(9):
            if board[x][col] == num:
                return False
                
        # Check 3x3 box
        start_row = row - row % 3
        start_col = col - col % 3
        for i in range(3):
            for j in range(3):
                if board[i + start_row][j + start_col] == num:
                    return False
        return True

    def solve(self, board):
        """Solve the Sudoku board using backtracking."""
        for i in range(9):
            for j in range(9):
                if board[i][j] == 0:
                    for num in range(1, 10):
                        if self.is_valid(board, i, j, num):
                            board[i][j] = num
                            if self.solve(board):
                                return True
                            board[i][j] = 0 # Backtrack
                    return False
        return True

    def fill_diagonal(self):
        """Fill the three 3x3 diagonal boxes to optimize generation."""
        for i in range(0, 9, 3):
            self.fill_box(i, i)

    def fill_box(self, row_start, col_start):
        """Fill a 3x3 box with random numbers 1-9."""
        num_list = list(range(1, 10))
        random.shuffle(num_list)
        index = 0
        for i in range(3):
            for j in range(3):
                self.board[row_start + i][col_start + j] = num_list[index]
                index += 1

    def generate_full_board(self):
        """Generate a completely filled, valid Sudoku board."""
        self.board = [[0 for _ in range(9)] for _ in range(9)]
        self.fill_diagonal()
        self.solve(self.board)
        self.solution = copy.deepcopy(self.board)

    def remove_digits(self, count):
        """Remove 'count' digits from the board to create the puzzle."""
        cells_to_remove = count
        while cells_to_remove > 0:
            cell_id = random.randint(0, 80)
            i = cell_id // 9
            j = cell_id % 9
            if self.board[i][j] != 0:
                self.board[i][j] = 0
                cells_to_remove -= 1

    def generate_puzzle(self, difficulty="Medium"):
        """Generate a new puzzle based on difficulty."""
        self.generate_full_board()
        cells_to_remove = self.difficulty_levels.get(difficulty, 45)
        self.remove_digits(cells_to_remove)
        return copy.deepcopy(self.board), copy.deepcopy(self.solution)

    def check_win(self, current_board):
        """Check if the current board matches the solution."""
        for i in range(9):
            for j in range(9):
                if current_board[i][j] != self.solution[i][j]:
                    return False
        return True

    @staticmethod
    def calculate_score(difficulty, time_seconds):
        """
        Calculate a score/rating based on time and difficulty.
        Returns a star rating (1-3) and a string message.
        """
        # Base targets in seconds
        targets = {
            "Easy": {"3_star": 300, "2_star": 600},       # 5 min, 10 min
            "Medium": {"3_star": 600, "2_star": 1200},    # 10 min, 20 min
            "Hard": {"3_star": 1200, "2_star": 2400}      # 20 min, 40 min
        }
        
        target = targets.get(difficulty, targets["Medium"])
        
        if time_seconds <= target["3_star"]:
            return 3, "Excellent! You are a Sudoku Master!"
        elif time_seconds <= target["2_star"]:
            return 2, "Great job! Keep practicing to get faster."
        else:
            return 1, "Good effort! Practice makes perfect."

# Example usage for testing logic
if __name__ == "__main__":
    logic = SudokuLogic()
    puzzle, solution = logic.generate_puzzle("Easy")
    print("Puzzle:")
    for row in puzzle: print(row)
    print("\nSolution:")
    for row in solution: print(row)
