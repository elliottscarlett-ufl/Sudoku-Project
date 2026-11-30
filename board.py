
import pygame
from cell import Cell
from sudoku_generator import SudokuGenerator


class Board:

    # were making the sudoko boars with its cells 
    def __init__(self, width, height, screen, difficulty):
        self.width = width
        self.height = height
        self.screen = screen
        self.difficulty = difficulty
        self.selected = None

        # values for the diffuclty that the assignment requires 
        difficulties = {
            "easy": 30,
            "medium": 40,
            "hard": 50
        }

        if isinstance(difficulty, str):
            removed = difficulties[difficulty.lower()]
        else:
            removed = difficulty

        # were generating the completed sudoku puzzle 
        generator = SudokuGenerator(9, removed)
        generator.fill_values()

        # we save the solution before removing numbers 
        self.solution = [row[:] for row in generator.get_board()]

        # here we remove the numbers based on the diffuculty the user selects 
        generator.remove_cells()

        # Saves the original puzzle so we can reset it later.
        self.original_board = [row[:] for row in generator.get_board()]
        self.board = [row[:] for row in self.original_board]

        # were creating the 81 cell objects using cell.py 
        self.cells = []

        for row in range(9):
            cell_row = []

            for col in range(9):
                cell = Cell(self.board[row][col], row, col, screen)

                # making sure each sell fits in the dimensions given
                cell.width = width / 9
                cell.height = height / 9

                cell_row.append(cell)

            self.cells.append(cell_row)

    # Draws the board, grid lines, and individual cells. 
    def draw(self):

        # gray background 
        background_color = (240, 240, 240)

        pygame.draw.rect(
            self.screen,
            background_color,
            (0, 0, self.width, self.height)
        )

        # black grid lines 
        grid_color = (0, 0, 0)

        for i in range(10):

            # thickness of the lines in the grid 
            thickness = 7 if i % 3 == 0 else 3

            # were placing each of the grid lines 
            x = min(int(i * self.width / 9), self.width - 1)
            y = min(int(i * self.height / 9), self.height - 1)

            # vertical 
            pygame.draw.line(
                self.screen,
                grid_color,
                (x, 0),
                (x, self.height - 1),
                thickness
            )

            # horizontal 
            pygame.draw.line(
                self.screen,
                grid_color,
                (0, y),
                (self.width - 1, y),
                thickness
            )

        # each of the sells 
        for row in self.cells:
            for cell in row:
                cell.draw()

    #were selecting the cell
    def select(self, row, col):

        #were making sure that the cell we select is actually inside the board 
        if 0 <= row < 9 and 0 <= col < 9:

            # were removing the selection from the older cell
            if self.selected is not None:
                old_row, old_col = self.selected
                self.cells[old_row][old_col].selected = False

            # ere we select the new cell 
            self.selected = (row, col)
            self.cells[row][col].selected = True

    # the coordinates of the mouse are convereed into a row and column
    def click(self, x, y):

        # is the mouse clicked in the board ?
        if 0 <= x < self.width and 0 <= y < self.height:

            columnclicked = int(((x + 1) * 9 - 1) // self.width)
            rowformouse = int(((y + 1) * 9 - 1) // self.height)

            return rowformouse, columnclicked

        return None

    # this can remove and clear numbers that the player enters 
    def clear(self):

        if self.selected is not None:

            currentrow, currentcolumn = self.selected
            currentcell = self.cells[currentrow][currentcolumn]

            if not currentcell.fixed:

                currentcell.set_cell_value(0)
                currentcell.set_sketched_value(0)
                self.update_board()

    #guess in cell thats temporary 
    def sketch(self, value):

        if self.selected is not None and 1 <= value <= 9:

            r, c = self.selected
            self.cells[r][c].set_sketched_value(value)

    def place_number(self, value=None):

        if self.selected is None:
            return False

        r, c = self.selected
        activecell = self.cells[r][c]

        #sketeched val if none is availbile 
        if value is None:
            value = activecell.sketched_value

        if activecell.fixed:
            return False

        if not 1 <= value <= 9:
            return False

        activecell.set_cell_value(value)
        activecell.set_sketched_value(0)

        self.update_board()

        return True

    # reseting the board to the og version
    def reset_to_original(self):

        for r in range(9):
            for c in range(9):

                currentcell = self.cells[r][c]

                currentcell.value = self.original_board[r][c]
                currentcell.sketched_value = 0
                currentcell.selected = False

        self.selected = None

        self.update_board()

    # are all of the cells filled or nah ?
    def is_full(self):

        if self.find_empty() is None:
            return True
        else:
            return False

    # making the 2d board list with the cell vlaues 
    def update_board(self):

        for r in range(9):
            for c in range(9):
                self.board[r][c] = self.cells[r][c].value

    # were looking for the first empty cell
    def find_empty(self):

        for r, cell_row in enumerate(self.cells):
            for c, currentcell in enumerate(cell_row):

                if currentcell.value == 0:
                    return r, c

        return None

    # were making sure it follows all of the rules 
    def check_board(self):

        self.update_board()

        digits = {1, 2, 3, 4, 5, 6, 7, 8, 9}

        for rowinpuzzle in self.board:
            if set(rowinpuzzle) != digits:
                return False

        # Checks that each column contains every digit from 1 to 9.
        for col in range(9):

            columnnumbers = set()

            for row in range(9):
                columnnumbers.add(self.board[row][col])

            if columnnumbers != digits:
                return False

        for startingrow in range(0, 9, 3):
            for startingcolumn in range(0, 9, 3):

                boxnumbers = set()

                for row in range(startingrow, startingrow + 3):
                    for col in range(startingcolumn, startingcolumn + 3):
                        boxnumbers.add(self.board[row][col])

                if boxnumbers != digits:
                    return False

        return True

    # the player can move using the arrow keys 
    def move_selection(self, row_change, col_change):

        if self.selected is None:

            self.select(4, 4)

        else:

            currentrow, currentcolumn = self.selected
            self.select(currentrow + row_change,
                        currentcolumn + col_change)
