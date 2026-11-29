# Author: Kristin Christensen
# GitHub username: chri-kris
# Date: 2025-05-26
# Description: This program defines an animal-themed abstract board game
#              where two players take turns moving games pieces with a variety
#              of move sets. When a player captures the other player's
#              cuttlefish piece, that player wins and the game ends.

class Piece:
    """
    This class is the parent class for a game piece on an AnimalGame game
    board. Each child class represents a specific type of piece with a
    unique move set, and contains the logic to determine a legal move for
    that piece type.

    This class, and its child classes, work in collaboration with the
    following classes:
    Player: the Player class initializes several Piece objects associated
        with a specific Player object.
    GameBoard: the GameBoard class updates the _location attribute for a
        Piece object when it is placed on the game board
    AnimalGame: the make_move() method in the AnimalGame class calls the
        Piece object's is_valid_move() method to help determine whether a
        player's intended move is legal.

    Attributes:
        _location (tuple): the piece's current position on the game board,
            represented as (row_index, col_index)
        _distance (int): the number of squares a piece can move
        _direction (str): indicates whether the piece moves orthogonally
            or diagonally
        _locomotion (str): indicates whether the piece moves by sliding
            or by jumping
        _type (str): the specific piece type
    """
    def __init__(self, location=None):
        """Creates a new Piece object"""
        self._location = location
        self._direction = None
        self._distance = None
        self._locomotion = None
        self._type = None

    def get_location(self):
        """Returns the current location of the game piece"""
        return self._location

    def set_location(self, new_location=None):
        """
        Updates the location of the game piece; if no new_location argument
        is provided, the game piece location is set to None
        """
        self._location = new_location

    def get_type(self):
        """Returns the specific piece type"""
        return self._type

    def is_valid_move(self, dest_square):
        """
        Checks a piece's movement rules to determine whether a move to the
        destination square is legal.
        Parameters:
            dest_square (tuple): the (row_index, col_index) of the intended
                destination square
        Returns True if the move is legal; otherwise, returns False
        """
        # checks movement rules that apply to all types of Piece objects
        min_index = 0  # the game board is 7x7 grid
        max_index = 6
        dest_row, dest_col = dest_square  # unpack tuple
        if dest_square == self._location:  # implies no movement
            return False
        elif dest_row < min_index or dest_row > max_index:  # destination square out of bounds
            return False
        elif dest_col < min_index or dest_row > max_index:
            return False
        else:
            return True

    def _alternate_move_set(self, location, dest_square, direction):
        """
        A private class method that checks a piece's alternate movement
        rules to determine whether a move to the destination square is legal
        Parameters:
            location (tuple): the (row_index, col_index) of the piece's
                current location on the game board
            dest_square (tuple): the (row_index, col_index) of the intended
                destination square
            direction (str): the direction of the piece's normal movement;
                direction is either "orthogonal" or "diagonal"
        Returns True if the intended destination square results in a legal
            move; otherwise, returns False
        """
        start_row, start_col = location
        dest_row, dest_col = dest_square

        if direction == "orthogonal":  # alternate move is one diagonal square
            if (dest_row == start_row - 1 and
                (dest_col == start_col - 1 or dest_col == start_col + 1)):
                return True
            elif (dest_row == start_row + 1 and
                  (dest_col == start_col - 1 or dest_col == start_col + 1)):
                return True
            else:
                return False
        else:  # normal move direction is diagonal and alternate move is one orthogonal square
            if (dest_row == start_row and
                (dest_col == start_col - 1 or dest_col == start_col + 1)):
                return True
            elif (dest_col == start_col and
                  (dest_row == start_row - 1 or dest_row == start_row + 1)):
                return True
            else:
                return False


class Chinchilla(Piece):
    """
    This class represents a chinchilla game piece with its specific
    movement rules.

    This class inherits from the Piece class and extends its functionality
    by defining the logic for its unique move set.

    Attributes:
        _location (tuple): the piece's current position on the game board,
            represented as (row_index, col_index)
        _distance (int): the number of squares a piece can move
        _direction (str): indicates whether the piece moves orthogonally
            or diagonally
        _locomotion (str): indicates whether the piece moves by sliding
            or by jumping
        _type (str): the specific piece type, "chinchilla"
    """
    def __init__(self, location=None):
        """Creates a new Chinchilla object"""
        super().__init__(location)
        self._direction = "diagonal"
        self._distance = 1
        self._locomotion = "sliding"
        self._type = "chinchilla"

    def is_valid_move(self, dest_square):
        """
        Checks a piece's movement rules to determine whether a move to the
        destination square is legal.
        This method extends the functionality of its parent class method
        by evaluating the destination square based on the movement rules
        specific to this Piece type.

        Parameters:
            dest_square (tuple): the (row_index, col_index) of the intended
                destination square
        Returns True if the move is legal; otherwise, returns False
        """
        # check the destination square using parent class movement rules
        parent_result = super().is_valid_move(dest_square)

        # check the destination square using specific class movement rules
        if parent_result:
            start_row, start_col = self._location
            dest_row, dest_col = dest_square
            move_dist = self._distance
            # logic for legal normal move rules
            if (dest_row == start_row - move_dist and
                (dest_col == start_col - move_dist or dest_col == start_col + move_dist)):
                return True
            elif (dest_row == start_row + move_dist and
                  (dest_col == start_col - move_dist or dest_col == start_col + move_dist)):
                return True
            # check logic for alternate move rules
            elif self._alternate_move_set(self._location, dest_square, self._direction):
                return True
            else:
                return False
        else:
            return False

class Wombat(Piece):
    """
    This class represents a wombat game piece with its specific
    movement rules.

    This class inherits from the Piece class and extends its functionality
    by defining the logic for its unique move set.

    Attributes:
        _location (tuple): the piece's current position on the game board,
            represented as (row_index, col_index)
        _distance (int): the number of squares a piece can move
        _direction (str): indicates whether the piece moves orthogonally
            or diagonally
        _locomotion (str): indicates whether the piece moves by sliding
            or by jumping
        _type (str): the specific piece type, "wombat"
    """
    def __init__(self, location=None):
        """Creates a new Wombat object"""
        super().__init__(location)
        self._direction = "orthogonal"
        self._distance = 4
        self._locomotion = "jumping"
        self._type = "wombat"

    def is_valid_move(self, dest_square):
        """
        Checks a piece's movement rules to determine whether a move to the
        destination square is legal.
        This method extends the functionality of its parent class method
        by evaluating the destination square based on the movement rules
        specific to this Piece type.

        Parameters:
            dest_square (tuple): the (row_index, col_index) of the intended
                destination square
        Returns True if the move is legal; otherwise, returns False
        """
        # check the destination square using parent class movement rules
        parent_result = super().is_valid_move(dest_square)

        # check the destination square using specific class movement rules
        if parent_result:
            start_row, start_col = self._location
            dest_row, dest_col = dest_square
            move_dist = self._distance
            # logic for legal normal move rules
            if (dest_row == start_row and
                (dest_col == start_col - move_dist or dest_col == start_col + move_dist)):
                return True
            elif (dest_col == start_col and
                  (dest_row == start_row - move_dist or dest_row == start_row + move_dist)):
                return True
            # check logic for alternate move rules
            elif self._alternate_move_set(self._location, dest_square, self._direction):
                return True
            else:
                return False
        else:
            return False


class Emu(Piece):
    """
    This class represents an emu game piece with its specific movement rules.

    This class inherits from the Piece class and extends its functionality
    by defining the logic for its unique move set.

    Attributes:
        _location (tuple): the piece's current position on the game board,
            represented as (row_index, col_index)
        _distance (int): the number of squares a piece can move
        _direction (str): indicates whether the piece moves orthogonally
            or diagonally
        _locomotion (str): indicates whether the piece moves by sliding
            or by jumping
        _type (str): the specific piece type, "emu"
    """
    def __init__(self, location=None):
        """Creates a new Emu object"""
        super().__init__(location)
        self._direction = "orthogonal"
        self._distance = 3
        self._locomotion = "sliding"
        self._type = "emu"

    def is_valid_move(self, dest_square):
        """
        Checks a piece's movement rules to determine whether a move to the
        destination square is legal.
        This method extends the functionality of its parent class method
        by evaluating the destination square based on the movement rules
        specific to this Piece type.

        Parameters:
            dest_square (tuple): the (row_index, col_index) of the intended
                destination square
        Returns True if the move is legal; otherwise, returns False
        """
        # check the destination square using parent class movement rules
        parent_result = super().is_valid_move(dest_square)

        # check the destination square using specific class movement rules
        if parent_result:
            start_row, start_col = self._location
            dest_row, dest_col = dest_square
            move_dist = self._distance
            # logic for legal normal move rules
            if (dest_row == start_row and
                (start_col - move_dist <= dest_col <= start_col + move_dist)):
                return True
            elif (dest_col == start_col and
                  (start_row - move_dist <= dest_row <= start_row + move_dist)):
                return True
            # check logic for alternate move rules
            elif self._alternate_move_set(self._location, dest_square, self._direction):
                return True
            else:
                return False
        else:
            return False


class Cuttlefish(Piece):
    """
    This class represents a cuttlefish game piece with its specific
    movement rules.

    This class inherits from the Piece class and extends its functionality
    by defining the logic for its unique move set.

    Attributes:
        _location (tuple): the piece's current position on the game board,
            represented as (row_index, col_index)
        _distance (int): the number of squares a piece can move
        _direction (str): indicates whether the piece moves orthogonally
            or diagonally
        _locomotion (str): indicates whether the piece moves by sliding
            or by jumping
        _type (str): the specific piece type, "cuttlefish"
    """
    def __init__(self, location=None):
        """Creates a new Cuttlefish object"""
        super().__init__(location)
        self._direction = "diagonal"
        self._distance = 2
        self._locomotion = "jumping"
        self._type = "cuttlefish"

    def is_valid_move(self, dest_square):
        """
        Checks a piece's movement rules to determine whether a move to the
        destination square is legal.
        This method extends the functionality of its parent class method
        by evaluating the destination square based on the movement rules
        specific to this Piece type.

        Parameters:
            dest_square (tuple): the (row_index, col_index) of the intended
                destination square
        Returns True if the move is legal; otherwise, returns False
        """
        # check the destination square using parent class movement rules
        parent_result = super().is_valid_move(dest_square)

        # check the destination square using specific class movement rules
        if parent_result:
            start_row, start_col = self._location
            dest_row, dest_col = dest_square
            move_dist = self._distance
            # logic for legal normal move rules
            if (dest_row == start_row - move_dist and
                (dest_col == start_col - move_dist or dest_col == start_col + move_dist)):
                return True
            elif (dest_row == start_row + move_dist and
                  (dest_col == start_col - move_dist or dest_col == start_col + move_dist)):
                return True
            # check logic for alternate move rules
            elif self._alternate_move_set(self._location, dest_square, self._direction):
                return True
            else:
                return False
        else:
            return False


class Player:
    """
    This class represents a player in the AnimalGame class. This class
    is responsible for initializing a player's specific set of associated
    game pieces.

    This class works in collaboration with the following classes:
    Piece: this class initializes several Piece objects that will be
        associated with a specific player.
    GameBoard: the GameBoard class is passed the lists of two players'
        game pieces to initialize the game board.
    AnimalGame: the AnimalGame class initializes two Player objects
        when initializing its data members.

    Attributes:
        _name (str): the player's color (tangerine or amethyst)
        _piece_list (list): a list of player's assigned Piece objects
    """
    def __init__(self, name):
        """Creates a new Player object"""
        self._name = name
        self._piece_list = self._setup_piece_list()

    def get_name(self):
        """Returns the player's name"""
        return self._name

    def get_piece_list(self):
        """Returns a list of the player's game pieces"""
        return self._piece_list

    def _setup_piece_list(self):
        """
        A private class method that initializes the player's pieces and adds
        them to the player's list of game pieces.
        Returns a list of Piece objects in order of their starting positions
        on the game board.
        """
        player_pieces = [Chinchilla(), Wombat(), Emu(), Cuttlefish(), Emu(), Wombat(), Chinchilla()]
        return player_pieces


class GameBoard:
    """
    This class represents the AnimalGame game board. This class is
    responsible for creating the game board and locating the players' game
    pieces on their starting positions. It is also responsible for
    maintaining a representation of the game board throughout game play.

    This class works in collaboration with the following classes:
    Piece: this class updates a Piece object's location attribute when the
        piece is placed on the game board.
    Player: this class takes two Player objects and places the game pieces
        associated with each player in their starting positions on the
        game board.
    AnimalGame: the AnimalGame class initializes a GameBoard object when
        initializing its data members.

    Attributes:
        _rows (int): the number of game board rows
        _columns (int): the number of game board columns
        _game_board (array): a 2D-array representing the current board condition,
            implemented as nested lists
    """
    def __init__(self, player1, player2):
        """Creates a new GameBoard object"""
        self._rows = 7
        self._columns = 7
        self._game_board = self._setup_game_board(player1, player2)

    def get_game_board(self):
        """Returns the 2D-array representing the game board"""
        return self._game_board

    def set_game_board(self, piece, start_square, dest_square=None):
        """
        Updates the 2D-array representing the game board to reflect changes
        in game piece locations
        Parameters:
            piece (obj): the Piece object to update
            start_square (tuple): the (row_index, col_index) of the
                piece's start square
            dest_square (tuple): the (row_index, col_index) of the
                piece's destination square
                if destination square is None, the piece is being removed
                from the board
        """
        if dest_square is None:  # piece is being removed from the board
            row, col = start_square
            self._game_board[row][col] = 0
        else:
            start_row, start_col = start_square
            dest_row, dest_col = dest_square

            self._game_board[start_row][start_col] = 0  # remove piece from start location
            self._game_board[dest_row][dest_col] = piece  # move piece to new location


    def _setup_game_board(self, player1, player2):
        """
        A private class method that creates a 2D-array representing the
        game board and populates the board with the players' pieces in
        their starting positions
        Parameters:
            player1 (obj): the first Player object
            player2 (obj): the second Player object
        """
        # create nested lists to represent 2D game board
        grid = [[0 for col in range(self._columns)] for row in range(self._rows)]

        player1_list = player1.get_piece_list()
        for index, piece in enumerate(player1_list):
            grid[0][index] = piece  # player1 pieces positioned on first row
            piece.set_location((0, index))

        player2_list = player2.get_piece_list()
        for index, piece in enumerate(player2_list):
            grid[self._rows - 1][index] = piece  # player2 pieces positioned on last row
            piece.set_location((self._rows - 1, index))

        return grid


class AnimalGame:
    """
    This class represents an animal-themed abstract board game. This class
    is responsible for initializing the players and game board, and controls
    the flow of game play by initiating player moves and maintaining player
    turn control. It also monitors the current game state in order to
    determine whether a player has won the game.

    This class works in collaboration with the following classes:
    Piece: this class calls the Piece method is_valid_move() to assist in
        determining whether a player's intended move is valid.
    Player: this class initializes two Player object when initializing
        its data members.
    GameBoard: this class initializes a GameBoard object when initializing
        its data members.

    Attributes:
        _players (list): a list of two Player objects
        _current_player (object): the Player object active in the current
            turn, initialized to the "tangerine" player
        _board (object): a GameBoard object
        _game_state (str): a string representing the current game state;
            game state is one of: "UNFINISHED", "TANGERINE_WON", "AMETHYST_WON"
    """
    def __init__(self):
        """Creates a new AnimalGame object"""
        self._players = [Player("tangerine"), Player("amethyst")]
        self._current_player = self._players[0]  # "tangerine" player always plays first
        self._board = GameBoard(self._players[0], self._players[1])
        self._game_state = "UNFINISHED"

    def get_game_state(self):
        """Returns the current game state"""
        return self._game_state

    def set_game_state(self, new_state):
        """Updates the game state when a player wins"""
        self._game_state = new_state

    def get_current_player(self):
        """Returns the Player object active in the current game turn"""
        return self._current_player

    def get_board(self):
        """Returns the game board with current game piece positions"""
        return self._board

    def _next_player(self):
        """
        A private class method that updates the _current_player attribute
        to the next player in the player list
        """
        if self._current_player == self._players[0]:
            self._current_player = self._players[1]
        else:
            self._current_player = self._players[0]

    def _get_piece_indexes(self, location):
        """
        A private class method that converts the string representation of
        a location on the game board to integer row and column indexes.
        Parameters:
            location (str): the representation of a square on the game board;
            the board columns are labeled "a" - "g", board rows are
            labeled 1 - 7.
        Returns a tuple (row_index, col_index) representing the row index and
            column index of the square in the 2D-array.
        """
        column = location[0]
        row = location[1]
        column_index = ord(column) - 97  # convert from ASCII representation
        row_index = int(row) - 1
        return row_index, column_index

    def _check_location_for_piece(self, piece_list, location):
        """
        A private class method that checks a given board location for the
        current player's game pieces
        Parameters:
            piece_list (list): a list of the current player's game pieces
            location (tuple): the (row_index, col_index) of the board
                square to check
        Returns the Piece object at the location, if one is found;
            otherwise, returns None
        """
        for piece in piece_list:
            if piece.get_location() == location:
                return piece
        return None

    def _check_path_to_destination(self, piece, start_square, dest_square):
        """
        A private class method that checks whether a piece's path to the
        destination square is blocked by another piece
        Parameters:
            piece (obj): the Piece object actively making a move
            start_square (tuple): the (row_index, col_index) of the piece's
                starting square
            dest_square (tuple): the (row_index, col_index) of the intended
                destination square
        Returns True if the active piece's path to the intended destination
            is clear; otherwise, returns False
        """
        if piece.get_type() == "emu":  # currently the only piece that can be blocked by another piece
            start_row, start_col = start_square
            dest_row, dest_col = dest_square
            row_difference = dest_row - start_row
            col_difference = dest_col - start_col
            game_board = self._board.get_game_board()

            # emu piece slides up to 3 spaces orthogonally
            if row_difference == 0:
                if col_difference < 0:  # piece is moving left
                    for index in range(1, abs(col_difference) - 1):  # ignore dest square
                        if game_board[start_row][start_col - index] != 0:  # path blocked
                            return False
                else:  # piece is moving right
                    for index in range(1, col_difference - 1):
                        if game_board[start_row][start_col + index] != 0:  # path blocked
                            return False
            else:  # col_difference == 0
                if row_difference < 0:  # piece is moving up
                    for index in range(1, abs(row_difference) - 1):  # ignore dest square
                        if game_board[start_row - index][start_col] != 0:  # path blocked
                            return False
                else:  # piece is moving down
                    for index in range(1, row_difference - 1):
                        if game_board[start_row + index][start_col] != 0:  # path blocked
                            return False
            return True
        else:
            return True

    def make_move(self, start_square, dest_square):
        """
        Initiates the current player's move. Determines whether the intended move
        is legal and completes the turn, turning game control to the next player.
        Parameters:
            start_square (str): the piece's starting square
            dest_square (str): the piece's intended destination square
        Returns False if start_square does not contain the current player's piece,
            if the piece cannot legally move to dest_square, or if the game has
            already been won;
            otherwise, returns True
        """
        # check to see if game has already been won
        if self.get_game_state() != "UNFINISHED":
            return False

        # convert string location names to (row_index, column_index)
        start_square_index = self._get_piece_indexes(start_square)
        dest_square_index = self._get_piece_indexes(dest_square)

        # get current player's list of game pieces
        current_player = self.get_current_player()
        player_pieces = current_player.get_piece_list()

        # check that player does not have a piece on dest_square (invalid move)
        if self._check_location_for_piece(player_pieces, dest_square_index) is not None: # player has piece on dest square
            return False

        # verify player has a piece on start square
        active_piece = self._check_location_for_piece(player_pieces, start_square_index)

        if active_piece is None:  # player does not have piece on start square
            return False

        # check whether intended move is valid for piece on start square
        if not active_piece.is_valid_move(dest_square_index):  # intended move is not a legal move
            return False

        # check whether path to dest square is blocked by another piece
        if not self._check_path_to_destination(active_piece, start_square_index, dest_square_index):  # path to destination blocked
            return False

        # all checks passed - make the move and complete the turn
        # check for opponent piece on destination square
        if current_player == self._players[0]:  # get currently inactive player
            opponent_player = self._players[1]
        else:
            opponent_player = self._players[0]
        opponent_pieces = opponent_player.get_piece_list()
        captured_piece = self._check_location_for_piece(opponent_pieces, dest_square_index)
        if captured_piece is not None:  # opponent player has a piece on dest square
            if captured_piece.get_type() == "cuttlefish":  # captured cuttlefish triggers game state change
                if current_player.get_name() == "tangerine":
                    self.set_game_state("TANGERINE_WON")
                else:
                    self.set_game_state("AMETHYST_WON")
            captured_piece.set_location()  # set captured piece location to None to remove from board
            self._board.set_game_board(captured_piece, dest_square_index)  # update game board

        active_piece.set_location(dest_square_index)  # update new location
        self._board.set_game_board(active_piece, start_square_index, dest_square_index)  # update game board
        self._next_player()  # transfer control to next player
        return True


    # for testing purposes
    # def display_board(self):
    #     """prints a representation of the current game board"""
    #     grid = self._board.get_game_board()
    #     for row in grid:
    #         for item in row:
    #             if item in self._players[0].get_piece_list():
    #                 print("X", end=" ")
    #             elif item in self._players[1].get_piece_list():
    #                 print("O", end=" ")
    #             else:
    #                 print(".", end=" ")
    #         print()


def main():
    game = AnimalGame()
    move_result = game.make_move('c2', 'c4')
    state = game.get_game_state()
    print(move_result)
    print(state)


if __name__ == "__main__":
    main()
