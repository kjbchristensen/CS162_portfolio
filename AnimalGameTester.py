import unittest

from AnimalGame import Piece, Chinchilla, Wombat, Emu, Cuttlefish, Player, GameBoard, AnimalGame

class TestAnimalGame(unittest.TestCase):
    """Contains unit tests for the AnimalGame project"""
    def test_piece_get_location(self):
        """
        Tests that get_location() returns the current location of a specific game piece;
        a piece's location is either None or a tuple representing the (row_index, column_index)
        of the square in a 2D-array.
        """
        chinchilla1 = Chinchilla()
        chinchilla2 = Chinchilla((1, 2))
        wombat1 = Wombat()
        wombat2 = Wombat((2, 5))
        emu1 = Emu()
        emu2 = Emu((3, 1))
        cuttlefish1 = Cuttlefish()
        cuttlefish2 = Cuttlefish((6, 0))

        # check that location == None when piece initialized without a location arg
        self.assertEqual(chinchilla1.get_location(), None)
        self.assertEqual(wombat1.get_location(), None)
        self.assertEqual(emu1.get_location(), None)
        self.assertEqual(cuttlefish1.get_location(), None)

        # check that location == correct value when initialized with a location arg
        self.assertTupleEqual(chinchilla2.get_location(), (1, 2))
        self.assertTupleEqual(wombat2.get_location(), (2, 5))
        self.assertTupleEqual(emu2.get_location(), (3, 1))
        self.assertTupleEqual(cuttlefish2.get_location(), (6, 0))

    def test_piece_set_location(self):
        """
        Tests that set_location() correctly updates the location of a specific game piece;
        a piece's location is either None or a tuple representing the (row_index, column_index)
        of the square in a 2D-array.
        """
        chinchilla = Chinchilla()
        wombat = Wombat()
        emu = Emu()
        cuttlefish = Cuttlefish()

        # set new location
        chinchilla.set_location((0, 2))
        wombat.set_location((1, 4))
        emu.set_location((4, 5))
        cuttlefish.set_location((4, 0))

        self.assertTupleEqual(chinchilla.get_location(), (0, 2))
        self.assertTupleEqual(wombat.get_location(), (1, 4))
        self.assertTupleEqual(emu.get_location(), (4, 5))
        self.assertTupleEqual(cuttlefish.get_location(), (4, 0))

    def test_piece_get_type(self):
        """
        Tests that get_type() returns the correct type for a specific piece;
        the four types are "chinchilla", "wombat", "emu", and "cuttlefish"
        """
        chinchilla = Chinchilla()
        wombat = Wombat()
        emu = Emu()
        cuttlefish = Cuttlefish()

        self.assertEqual(chinchilla.get_type(), "chinchilla")
        self.assertEqual(wombat.get_type(), "wombat")
        self.assertEqual(emu.get_type(), "emu")
        self.assertEqual(cuttlefish.get_type(), "cuttlefish")

    def test_piece_is_valid_move(self):
        """
        Tests that is_valid_move() correctly determines whether an intended move is legal;
        tests cases universal to all piece types
        """
        chinchilla = Chinchilla((0, 0))  # set initial positions for pieces
        cuttlefish = Cuttlefish((0, 3))

        # return False if the destination square == the start square (the piece's current location)
        dest_square = (0, 0)  # row_index, col_index of intended destination
        self.assertEqual(chinchilla.is_valid_move(dest_square), False)
        dest_square = (0, 3)
        self.assertEqual(cuttlefish.is_valid_move(dest_square), False)

        # return False if destination square is out of bounds
        dest_square = (0, 7)  # valid column index range [0, 6]
        self.assertEqual(chinchilla.is_valid_move(dest_square), False)
        self.assertEqual(cuttlefish.is_valid_move(dest_square), False)
        dest_square = (7, 0)  # valid row index range [0, 6]
        self.assertEqual(chinchilla.is_valid_move(dest_square), False)
        self.assertEqual(cuttlefish.is_valid_move(dest_square), False)
        dest_square = (-1, -1)
        self.assertEqual(chinchilla.is_valid_move(dest_square), False)
        self.assertEqual(cuttlefish.is_valid_move(dest_square), False)

    def test_chinchilla_is_valid_move(self):
        """Tests that is_valid_move() correctly determines legal moves for Chinchilla piece type"""
        chinchilla = Chinchilla((2, 2))  # initialize with specific position

        # normal move: 1 diagonal slide, alternate move: 1 orthogonal slide

        # returns False if destination square is an illegal move for Chinchilla piece type
        # more than 1 diagonal space
        self.assertEqual(chinchilla.is_valid_move((0, 0)), False)
        self.assertEqual(chinchilla.is_valid_move((4, 4)), False)
        # more than 1 orthogonal space
        self.assertEqual(chinchilla.is_valid_move((0, 2)), False)
        self.assertEqual(chinchilla.is_valid_move((2, 0)), False)

        # otherwise, returns True
        # check normal move - exactly 1 diagonal space
        self.assertEqual(chinchilla.is_valid_move((1, 1)), True)
        self.assertEqual(chinchilla.is_valid_move((1, 3)), True)
        self.assertEqual(chinchilla.is_valid_move((3, 3)), True)
        self.assertEqual(chinchilla.is_valid_move((3, 1)), True)
        # check alternate move - exactly 1 orthogonal space
        self.assertEqual(chinchilla.is_valid_move((2, 1)), True)
        self.assertEqual(chinchilla.is_valid_move((2, 3)), True)
        self.assertEqual(chinchilla.is_valid_move((1, 2)), True)
        self.assertEqual(chinchilla.is_valid_move((3, 2)), True)

    def test_wombat_is_valid_move(self):
        """Tests that is_valid_move() correctly determines legal moves for Wombat piece type"""
        wombat = Wombat((1, 1))  # initialize with specific position

        # normal move: 4 orthogonal jump, alternate move: 1 diagonal jump

        # returns False if destination square is an illegal move for Wombat piece type
        # less than 4 orthogonal spaces
        self.assertEqual(wombat.is_valid_move((1, 2)), False)
        self.assertEqual(wombat.is_valid_move((2, 1)), False)
        # more than 4 orthogonal spaces
        self.assertEqual(wombat.is_valid_move((1, 6)), False)
        self.assertEqual(wombat.is_valid_move((6, 1)), False)
        # exactly 4 diagonal spaces
        self.assertEqual(wombat.is_valid_move((5, 5)), False)

        # otherwise, returns True
        # check normal move - exactly 4 orthogonal spaces
        self.assertEqual(wombat.is_valid_move((1, 5)), True)
        self.assertEqual(wombat.is_valid_move((5, 1)), True)
        # check alternate move - exactly 1 diagonal space
        self.assertEqual(wombat.is_valid_move((0, 0)), True)
        self.assertEqual(wombat.is_valid_move((0, 2)), True)
        self.assertEqual(wombat.is_valid_move((2, 2)), True)
        self.assertEqual(wombat.is_valid_move((2, 0)), True)

    def test_emu_is_valid_move(self):
        """Tests that is_valid_move() correctly determines legal moves for Emu piece type"""
        emu = Emu((0, 3))  # initialize with specific position

        # normal move: 3 orthogonal slide, alternate move: 1 diagonal slide

        # returns False if destination square is an illegal move for Emu piece type
        # more than 3 orthogonal spaces
        self.assertEqual(emu.is_valid_move((4, 3)), False)
        # exactly 3 diagonal spaces
        self.assertEqual(emu.is_valid_move((3, 0)), False)
        self.assertEqual(emu.is_valid_move((3, 6)), False)

        # otherwise, returns True
        # check normal moves - up to three orthogonal spaces
        self.assertEqual(emu.is_valid_move((1, 3)), True)
        self.assertEqual(emu.is_valid_move((2, 3)), True)
        self.assertEqual(emu.is_valid_move((3, 3)), True)
        self.assertEqual(emu.is_valid_move((0, 2)), True)
        self.assertEqual(emu.is_valid_move((0, 5)), True)
        self.assertEqual(emu.is_valid_move((0, 0)), True)
        self.assertEqual(emu.is_valid_move((0, 6)), True)
        # check alternate moves - exactly 1 diagonal space
        self.assertEqual(emu.is_valid_move((1, 2)), True)
        self.assertEqual(emu.is_valid_move((1, 4)), True)

    def test_cuttlefish_is_valid_move(self):
        """Tests that is_valid_move() correctly determines legal moves for Cuttlefish piece type"""
        cuttlefish = Cuttlefish((3, 3))  # initialize with specific position

        # normal move: 2 diagonal jump, alternate move: 1 orthogonal slide

        # returns False if destination square is an illegal move for Cuttlefish piece type
        # less than 2 diagonal spaces
        self.assertEqual(cuttlefish.is_valid_move((2, 2)), False)
        self.assertEqual(cuttlefish.is_valid_move((2, 4)), False)
        # more than 2 diagonal spaces
        self.assertEqual(cuttlefish.is_valid_move((0, 6)), False)
        self.assertEqual(cuttlefish.is_valid_move((6, 6)), False)
        # exactly 2 orthogonal spaces
        self.assertEqual(cuttlefish.is_valid_move((1, 3)), False)

        # otherwise, returns True
        # check normal moves - exactly 2 diagonal spaces
        self.assertEqual(cuttlefish.is_valid_move((1, 1)), True)
        self.assertEqual(cuttlefish.is_valid_move((1, 5)), True)
        self.assertEqual(cuttlefish.is_valid_move((5, 1)), True)
        self.assertEqual(cuttlefish.is_valid_move((5, 5)), True)
        # check alternate moves - exactly 1 orthogonal space
        self.assertEqual(cuttlefish.is_valid_move((3, 2)), True)
        self.assertEqual(cuttlefish.is_valid_move((3, 4)), True)
        self.assertEqual(cuttlefish.is_valid_move((2, 3)), True)
        self.assertEqual(cuttlefish.is_valid_move((2, 4)), True)

    def test_player_get_name(self):
        """Tests that get_name() returns the player's name"""
        player1 = Player("tangerine")
        player2 = Player("amethyst")
        self.assertEqual(player1.get_name(), "tangerine")
        self.assertEqual(player2.get_name(), "amethyst")

    def test_player_get_piece_list(self):
        """
        Tests that the private class method _setup_piece_list() correctly initializes
        a list of 7 individual game pieces when a new Player object is initialized.
        Tests that get_piece_list() correctly returns the list of a player's pieces"""
        player1 = Player("tangerine")  # init() calls private method _setup_piece_list()
        player2 = Player("amethyst")
        # the list of player pieces defined by _setup_piece_list() when a new player is initialized
        player_pieces = [Chinchilla(), Wombat(), Emu(), Cuttlefish(), Emu(), Wombat(), Chinchilla()]

        # check that the correct piece types are returned
        self.assertListEqual([piece.get_type() for piece in player1.get_piece_list()], [piece.get_type() for piece in player_pieces])
        self.assertListEqual([piece.get_type() for piece in player2.get_piece_list()], [piece.get_type() for piece in player_pieces])

    def test_gameboard_get_game_board(self):
        """Tests that get_game_board() returns the current state of the game board"""
        player1 = Player("tangerine")
        player2 = Player("amethyst")
        board = GameBoard(player1, player2)

        # check that initial board state is correctly returned
        current_board = board.get_game_board()
        # check location of first tangerine piece
        self.assertEqual(current_board[0][0], player1.get_piece_list()[0])
        # check location of first amethyst piece
        self.assertEqual(current_board[6][0], player2.get_piece_list()[0])

        # set new locations for pieces and check that the updated board state is correctly returned
        player1.get_piece_list()[0].set_location((1, 1))
        player2.get_piece_list()[0].set_location(5, 1)
        current_board = board.get_game_board()
        self.assertEqual(current_board[1][1], player1.get_piece_list()[0])
        self.assertEqual(current_board[5][1], player2.get_piece_list()[0])

    def test_animalgame_get_game_state(self):
        """Tests that get_game_state() returns the correct game state when a new game is initialized"""
        # check that game state is correctly initialized as "UNFINISHED"
        game = AnimalGame()
        self.assertEqual(game.get_game_state(), "UNFINISHED")

    def test_animalgame_set_game_state(self):
        """
        Tests that set_game_state() correctly updates the game state and
        get_game_state() correctly returns the updated game state
        """
        game = AnimalGame()
        game.set_game_state("TANGERINE_WON")
        self.assertEqual(game.get_game_state(), "TANGERINE_WON")
        game.set_game_state("AMETHYST_WON")
        self.assertEqual(game.get_game_state(), "AMETHYST_WON")

    def test_animalgame_get_current_player(self):
        """
        Tests that get_current_player() returns the correct active player;
        when first initialized, the current active player is always the
        "tangerine" player.
        Tests that the private class method _next_player() correctly updates the
        current player at the end of a turn when called by make_move().
        """
        game = AnimalGame()
        # check that the correct active player is returned when a new game is initialized
        current_player = game.get_current_player()
        self.assertEqual(current_player.get_name(), "tangerine")

        # check that the correct player is returned after the first turn is complete
        game.make_move("a1", "b1")  # calls _next_player()
        current_player = game.get_current_player()
        self.assertEqual(current_player.get_name(), "amethyst")

        # check that the correct player is returned after the second turn is complete
        game.make_move("g7", "f7")  # calls _next_player()
        current_player = game.get_current_player()
        self.assertEqual(current_player.get_name(), "tangerine")

    def test_animalgame_make_move_1(self):
        """
        Tests that make_move() correctly checks whether the game has already been won;
        if the game state is not "UNFINISHED", make_move() returns False
        """
        game = AnimalGame()  # game_state initialized to "UNFINISHED"
        game.set_game_state("TANGERINE_WON")
        self.assertEqual(game.make_move("a1", "b1"), False)

    def test_animalgame_make_move_2(self):
        """
        Tests that make_move() correctly verifies whether the current player
        has a piece on the start square and/or the destination square.
        Tests that the private class method _get_piece_indexes() correctly
        converts the string representation of a square to a reference to the
        square's (row_index, column_index).
        """
        game = AnimalGame()
        current_player = game.get_current_player()  # current player is "tangerine"

        # "tangerine" player does not have a piece on the start square
        self.assertEqual(game.make_move("a2", "b2"), False)
        # "tangerine" player has a piece on the destination square
        self.assertEqual(game.make_move("a1", "b1"), False)
        # "tangerine" player has a piece on the start square and does not have a piece on the dest square
        self.assertEqual(game.make_move("a1", "b2"), True)
        piece = current_player.get_piece_list()[0]  # tangerine piece starting on "a1" is first piece in list
        self.assertTupleEqual(piece.get_location(), (1, 1))
                    # _get_piece_indexes() converted the string "b2" to the square index (1, 1)

    def test_animalgame_make_move_3(self):
        """
        Tests that make_move() correctly calls is_valid_move() to check the piece's
        specific move set.
        """
        game = AnimalGame()

        # test a valid move for "tangerine" player
        self.assertEqual(game.make_move("a1", "b2"), True)
        # test an invalid move for "amethyst" player
        self.assertEqual(game.make_move("g7", "e6"), False)

    def test_animalgame_make_move_4(self):
        """
        Tests that make_move() always updates the active player at the end
        of the turn regardless of whether the intended move is legal or illegal
        """
        game = AnimalGame()

        # test a valid move for "tangerine" player
        self.assertEqual(game.make_move("a1", "b2"), True)
        self.assertEqual(game.get_current_player().get_name(), "amethyst")
        # test an invalid move for "amethyst" player
        self.assertEqual(game.make_move("g7", "e6"), False)
        self.assertEqual(game.get_current_player().get_name(), "tangerine")

    def test_animalgame_make_move_5(self):
        """
        Tests that make_move() correctly identifies an opponent piece on the
        intended destination square and removes the piece from the game board;
        if the opponent piece is a Cuttlefish object, tests that make_move()
        correctly updates the game state to show a win condition is met.
        """
        # moves result in captured cuttlefish
        game1 = AnimalGame()
        game1.make_move("e1", "e4")
        game1.make_move("a7", "b6")
        game1.make_move("e4", "e6")
        game1.make_move("b6", "a5")
        game1.make_move("e6", "d7")  # tangerine captures amethyst cuttlefish
        captured_piece = game1.get_current_player().get_piece_list()[3]
        self.assertEqual(captured_piece.get_location(), None)  # amethyst's cuttlefish removed from game
        self.assertEqual(game1.get_game_state(), "TANGERINE_WON")

        # moves result in captured piece other than cuttlefish
        game2 = AnimalGame()
        game2.make_move("a1", "b2")
        game2.make_move("b7", "b3")
        game2.make_move("b2", "a3")
        game2.make_move("b3", "c2")
        game2.make_move("a3", "a4")
        game2.make_move("c2", "b1")  # amethyst captures tangerine wombat
        captured_piece = game2.get_current_player().get_piece_list()[1]  # tangerine's wombat removed from game
        self.assertEqual(captured_piece.get_location(), None)
        self.assertEqual(game2.get_game_state(), "UNFINISHED")


if __name__ == "__main__":
    unittest.main()
