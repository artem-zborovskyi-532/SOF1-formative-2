#  (40 marks) User Defined Data Structures
#     The code for this question must be written in the provided file question_5.py.
#
#     In this question, we will start building the game Blotris, a knock-off version of Tetris™. The aim is
#     to add many random shapes to the board before we cannot add more. In Figure 3 we can see
#     how a shape is added at a given position. When a row is fully occupied, it is removed and the
#     rows above that row are shifted down. For example, when adding the shape in Figure 3, two
#     rows are fully occupied. Figure 4 shows how these two rows are removed and how the rows
#     above them are shifted down.
#         (i) [10 marks] Implement a class Blotris, with a constructor that takes two integer
#             parameters rows and cols in that order. The parameter rows represents the number of rows
#             on the board, and cols the number of columns. The board shown in Figure 3 was constructed
#             with 8 rows and 5 columns.
#             • the class Blotris has an instance attribute _board which is a 2D list of integers
#             representing the board. The value 0 represents an empty block, the value 1 an occupied
#             block.
#             • the constructor should initialise _board to a 2D list of rows rows and cols columns
#             containing only zeros.
#             • The constructor raises a ValueError if rows or cols is not greater or equal to 5.
#             • You can add more instance attributes if needed.
#         (ii) [15 marks] Implement the method add(self, shape, row, col) that adds a shape
#             to a game board at row row and column col. The pair (row, col) is where the top-left corner
#             of the shape should be. Figure 3 shows a shape added at row = 3 and col = 1. Remember
#             rows and columns start at index 0.
#             Figure 3: Example of adding a shape to the game board at row 3 column 1, that is the fourth row
#             and the second column.
#             A shape is represented by a 2D list, where 0 represents an empty block and 1 an occupied block.
#             For example, the shape added in figure 3 is represented by:
#             [[1, 1], [1, 0], [1, 0], [1, 0]]
#             • A shape can be added at a given position on the board only if it does not overlap an
#             occupied block and is within the bounds of the board. For example, the shape in Figure 3
#             could not be added at row = 3 and col = 0.
#             • If a shape can be added, then the board is changed accordingly and the method add
#             returns True. Otherwise, the method returns False and the board remains unchanged.
#             • If the shape is out of the boundary of the board, the method returns False but must not
#             raise an exception.
#         (iii) [15 marks] Implement the method update(self) that updates the board, that is removes
#             fully occupied rows and shift down the rows above accordingly. Figure 4 shows an example. In
#             this example, rows 4 and 6 must be removed (red marks), and all rows above shifted accordingly.
#             It can be done in several steps, first by removing the full row closest to the bottom and shifting
#             the rows above, then removing the next full row closest to the bottom and shifting the rows above,
#             and so on until there are no more full rows on the board. Using this algorithm, some rows may be
#             shifted multiple times. If you prefer you can implement your own algorithm to solve the problem.
#             It should be noted the size of the board must not change. The method does not return anything.

class Blotris:
    def __init__(self, rows:int, cols:int):
        if rows < 5 or cols < 5:
            raise ValueError("Error: Invalid number of rows or columns.")
        self._board = [[0 for _ in range(cols)] for _ in range(rows)]

    def add(self, shape:list[list[int]], row:int, col:int) -> bool:
        shape_height = len(shape)
        shape_width = len(shape[0])

        board_height = len(self._board)
        board_width = len(self._board[0])

        if row < 0 or col < 0:
            return False
        if row + shape_height > board_height or col + shape_width > board_width:
            return False

        new_board = [r[:] for r in self._board]

        for r in range(shape_height):
            for c in range(shape_width):
                if shape[r][c] == 0:
                    continue
                if new_board[row + r][col + c] == 1:
                    return False
                new_board[row + r][col + c] = 1

        self._board = new_board
        return True
    
    def update(self):
        board_height = len(self._board)
        board_width = len(self._board[0])

        new_board = [row[:] for row in self._board]

        empty_row = [0] * board_width

        r = board_height - 1
        while r >= 0:
            if all(cell == 1 for cell in new_board[r]):
                for i in range(r, 0, -1):
                    new_board[i] = new_board[i - 1][:]
                new_board[0] = empty_row[:]
            else:
                r -= 1
        
        self._board = new_board