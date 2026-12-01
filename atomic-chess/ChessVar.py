# Author: Brandon Smith
# GitHub username: OnYourL3ft
# Date: 05/29/2024
# Description: Write a program that simulates an abstract version of Chess called 
# Atomic Chess. Captures are suicidal and blow up pieces in the adjacent squares, with exception of pawns. 
# Blowing up the opponents King is a win. Pawns cannot be promoted. Standard chess 
# piece movement rules apply.


class ChessVar():
    """
    Represents a Chess game with pieces, players, and game board. Will communicate with the Player class 
    to initialize starting game piece inventory and with the Piece Class (and subclasses) to initialize 
    each piece on the board as an object. As pieces are blown up, they will be removed from the board and 
    from the affected players inventory through the Player class.
    """

    def __init__(self):
        """
        initializes game with game board, pieces (as objects), and players as attributes
        """
        w_king, w_queen, w_rook, w_bishop, w_knight, w_pawn = '\u2654', \
        '\u2655', '\u2656', '\u2657', '\u2658', '\u2659'

        b_king, b_queen, b_rook, b_bishop, b_knight, b_pawn = '\u265A', \
        '\u265B', '\u265C', '\u265D', '\u265E', '\u265F'
        
        self._board = [
            [b_rook, b_knight, b_bishop, b_queen, b_king, b_bishop, b_knight, b_rook],
            [b_pawn, b_pawn, b_pawn, b_pawn, b_pawn, b_pawn, b_pawn, b_pawn ],
            [' ', ' ', ' ', ' ', ' ', ' ', ' ', ' '],
            [' ', ' ', ' ', ' ', ' ', ' ', ' ', ' '],
            [' ', ' ', ' ', ' ', ' ', ' ', ' ', ' '],
            [' ', ' ', ' ', ' ', ' ', ' ', ' ', ' '],
            [w_pawn, w_pawn, w_pawn, w_pawn, w_pawn, w_pawn, w_pawn, w_pawn],
            [w_rook, w_knight, w_bishop, w_queen, w_king, w_bishop, w_knight, w_rook]
        ]

        # use gameboard diagram to initialize all piece objects and assign to board
        row_num = 8
        ch = 'a'
        for row in self._board:
            index = 0
            column = ch
            for piece in row:
                location = str(column) + str(row_num)
                if piece == b_rook or piece == w_rook:
                    if piece == b_rook:
                        row[index] = Rook(location, b_rook)
                    else:
                        row[index] = Rook(location, w_rook)
                elif piece == b_knight or piece == w_knight:
                    if piece == b_knight:
                        row[index] = Knight(location, b_knight)
                    else:
                        row[index] = Knight(location, w_knight)
                elif piece == b_bishop or piece == w_bishop:
                    if piece == b_bishop:
                        row[index] = Bishop(location, b_bishop)
                    else:
                        row[index] = Bishop(location, w_bishop)
                elif piece == b_king or piece == w_king:
                    if piece == b_king:
                        row[index] = King(location, b_king)
                    else:
                        row[index] = King(location, w_king)
                elif piece == b_queen or piece == w_queen:
                    if piece == b_queen:
                        row[index] = Queen(location, b_queen)
                    else:
                        row[index] = Queen(location, w_queen)
                elif piece == b_pawn or piece == w_pawn:
                    if piece == b_pawn:
                        row[index] = Pawn(location, b_pawn)
                    else:
                        row[index] = Pawn(location, w_pawn)
                column = chr(ord(column) + 1)
                index += 1
            row_num -= 1

        # initialize player_2, set piece inventory, and color
        player_2 = Player(self._board[0] + self._board[1])
        player_2.set_color('Black')
        for piece in player_2.get_pieces():
            piece.set_color('Black')

        # initialize player_1, set piece inventory, color, and turn
        player_1 = Player(self._board[6] + self._board[7])
        player_1.set_color('White')
        player_1.set_turn(True)
        for piece in player_1.get_pieces():
            piece.set_color('White')

        self._player_1 = player_1
        self._player_2 = player_2

        self._turn_number = 0
    
    def get_game_state(self):
        """
        returns whether game is Unfinished, Black Won, or White Won. 
        """
        if self._player_1.has_king():
            if self._player_2.has_king():
                return "UNFINISHED"
            else:
                return "WHITE_WON"
        elif self._player_2.has_king():
            return "BLACK_WON"
        
    
    def make_move(self, square_1, square_2):
        """
        Takes two parameters. square_1 which is the "from" square and square_2 which is the destination
        square. 
        Returns False if square_1 being is not owned by current player whose turn it is, or if
        move is not allowed (not correct pattern or piece cannot be captured), or game is ended. 
        Otherwise, returns True.
        Calls get_get_pieces_in_blast_zone and blow_up methods if piece1 is capturing
        """
        # if game has already been won, return false
        game_state = self.get_game_state()
        if game_state != "UNFINISHED":
            return False

        # if square 1 or square 2 are off board or same square then return false
        if len(square_1) < 2 or len(square_2) < 2:
            return False
        elif square_1[0] not in 'abcdefgh' or len(square_1) > 2 or int(square_1[1]) > 8:
            return False
        elif square_2[0] not in 'abcdefgh' or len(square_2) > 2 or int(square_2[1]) > 8:
            return False
        elif square_2 == square_1:
            return False
        
        piece_1 = self.get_piece(square_1)
        piece_2 = self.get_piece(square_2)

        # if square 1 has no piece, return False
        if piece_1 == " ":
            return False
        
        # if player 1's turn, evaluate move
        if self._player_1.get_turn():
            player = 'White'
            # if piece doesn't belong to player 1, return False
            if piece_1.get_color() != player:
                return False
            # if square 2 is empty, make move 
            elif piece_2 == " ":
                # if valid move, make move and return True
                if piece_1.is_valid_move(square_1, square_2, self._board):
                    self.move_piece(piece_1, square_1, square_2)
                    return True
                else:
                    return False
            # if square 2 already belongs to player, return False
            elif piece_2.get_color() == player:
                return False
            # square 2 has a piece in it and it doesn't belong to player
            else:
                # if move is valid, blow up piece_1, piece_2, and pieces adjacent to piece_2, except pawns
                if piece_1.is_valid_move(square_1, square_2, self._board) and type(piece_1) != King:
                    pieces_in_blast_zone = self.get_pieces_in_blast_zone(square_2)
                    # check for both players Kings in blast zone. Return False if both Kings in blast zone
                    for piece in pieces_in_blast_zone:
                        if type(piece) == King and piece.get_color() == 'White':
                            for piece2 in pieces_in_blast_zone:
                                if type(piece2) == King and piece.get_color() == 'Black':
                                    return False
                    #Both Kings not in blast zone. Blow up pieces and change Players' turns
                    self.blow_up(pieces_in_blast_zone, piece_1, piece_2)
                    self._player_1.set_turn(not self._player_1.get_turn())
                    self._player_2.set_turn(not self._player_2.get_turn())
                    return True
                else:
                    return False
        # if player 2's turn, evaluate move
        else:
            player = 'Black'
            # if piece 1 doesn't belong to player 2, return False
            if piece_1.get_color() != player:
                return False
            # if square 2 is empty, make move
            elif piece_2 == " ":
                if piece_1.is_valid_move(square_1, square_2, self._board):
                    self.move_piece(piece_1, square_1, square_2)
                    return True
                else:
                    return False
            # if square 2 already belongs to player, return False
            elif piece_2.get_color() == player:
                return False
            # square_2 has a piece in it and it doesn't belong to the player
            else:
                # if move is valid, blow up piece_1, piece_2, and pieces adjacent to piece_2, except pawns
                if piece_1.is_valid_move(square_1, square_2, self._board):
                    pieces_in_blast_zone = self.get_pieces_in_blast_zone(square_2)
                    # check for both players Kings in blast zone. Return False if both Kings in blast zone
                    for piece in pieces_in_blast_zone:
                        if type(piece) == King and piece.get_color() == 'White':
                            for piece2 in pieces_in_blast_zone:
                                if type(piece2) == King and piece.get_color() == 'Black':
                                    return False
                    #Both Kings not in blast zone. Blow up pieces and change Players' turns
                    self.blow_up(pieces_in_blast_zone, piece_1, piece_2)
                    self._player_1.set_turn(not self._player_1.get_turn())
                    self._player_2.set_turn(not self._player_2.get_turn())
                    return True
                else:
                    return False
    
    def print_board(self):
        """
        prints current graphical representation of game board
        """
        column_header = "   a    b    c    d    e    f    g    h"
        index = 8
        rowline = "  _______________________________________"
        columnline = "|"

        print(column_header)
        for row in self._board:
            print(rowline)
            print(index, end = "")
            for piece in row:
                if piece != " ":
                    print(columnline, piece.display()," ", end="")
                else:
                    print(columnline, piece," ", end="")
            print(columnline, index)
            index -= 1
        print(column_header)
    
    def blow_up(self, pieces_in_blast_zone, square_1_piece, square_2_piece):
        """
        Takes as parameters a list of pieces in the blast zonethe capturing piece (square_1_piece), and
        captured piece (square_2_piece). 
        Removes all pieces, except pawns, from adjacent squares on board and from players 
        piece inventory
        """
        
        # if piece is not Pawn and piece is not " " remove from player inventory and remove from board
        # check for valid inventory done at player level
        for piece in pieces_in_blast_zone:
            if piece != " ":
                if piece.get_type() != "pawn":
                    self._player_1.remove_piece(piece)
                    self._player_2.remove_piece(piece)
                    self.remove_piece_from_board(piece)
        
        # captures are always suicidal, so remove capturing piece
        self._player_1.remove_piece(square_1_piece)
        self._player_2.remove_piece(square_1_piece)
        self.remove_piece_from_board(square_1_piece)

        # captured piece is always blown up, so remove captured piece
        self._player_1.remove_piece(square_2_piece)
        self._player_2.remove_piece(square_2_piece)
        self.remove_piece_from_board(square_2_piece)
    
    def get_piece(self, square):
        """
        Takes a square as parameter and returns the piece in that square
        """
        column, row = self.translate_square(square)

        return self._board[row][column]
    
    def move_piece(self, piece, square_1, square_2):
        """
        takes a piece and two board squares as parameters and moves the piece from square 1
        to square 2. Changes player turn after move. 
        """
        piece.set_location(square_2)
        column, row = self.translate_square(square_1)
        self._board[row][column] = " "

        column, row = self.translate_square(square_2)
        self._board[row][column] = piece

        self._player_1.set_turn(not self._player_1.get_turn())
        self._player_2.set_turn(not self._player_2.get_turn())

    def translate_square(self, square):
        """
        Takes a square, such as 'b2', as a parameter and translates to index/element positions on board and
        returns the indexes
        """
        columns = "abcdefgh"
        column_num = columns.index(square[0])
        row = 8 - int(square[1])

        return column_num, row
    
    def remove_piece_from_board(self, piece):
        """
        removes piece from game board by getting piece passed as parameter, translating alebraic notation
        to indexes/elements of board, and setting board location to " ", to represent empty square. 
        """
        column, row = self.translate_square(piece.get_location())
        self._board[row][column] = " "

    def get_pieces_in_blast_zone(self, square_2):
        """
        Returns a list of pieces in the blast zone. Takes a target square (square_2) as a parameter
        """
        column, row = self.translate_square(square_2)

        # list for all pieces in blast zone, except piece in square_2 and square_1
        pieces_in_blast_zone = []
        increment = 0

        # add pieces to the right and to the left of square_2 if onboard
        if increment == 0:
            if column - 1 > -1:
                pieces_in_blast_zone.append(self._board[row][column - 1])
            if column + 1 < 8:
                pieces_in_blast_zone.append(self._board[row][column + 1])
            increment += 1

        # add adjacent pieces in row above square_2 if on board
        if (row - 1 > -1):
            piece = self._board[row- increment][column]
            pieces_in_blast_zone.append(piece)
            if (column+ increment) < 8:
                piece = self._board[row - increment][column + increment]
                pieces_in_blast_zone.append(piece)
            if (column - increment > -1):
                piece = self._board[row - increment][column - increment]
                pieces_in_blast_zone.append(piece)
        
        # add adjacent pieces in row below square_2 if on board
        if (row + 1 < 8):
            piece = self._board[row + increment][column]
            pieces_in_blast_zone.append(piece)
            if (column + increment < 8):
                piece = self._board[row + increment][column + increment]
                pieces_in_blast_zone.append(piece)
            if (column - increment > -1):
                piece = self._board[row + increment][column - increment]
                pieces_in_blast_zone.append(piece)

        # return list of pieces in the blast zone
        return pieces_in_blast_zone



class Player():
    """
    Represents a player with chess pieces remaining, color, and turn. Communicates with the ChessVar class
    to place game pieces on the board for each player, track piece inventory for each player,
    and track the players turns after each successful move.
    """
    def __init__(self, pieces):
        """
        Takes a a parameter a list of pieces.
        Initializes a player with all game pieces, color, and turn status
        """
        self._pieces = pieces
        self._turn = False
        self._color = ''
    
    def get_turn(self):
        """
        returns True if players turn or False if not players turn
        """
        return self._turn
    
    def set_turn(self, is_turn):
        """
        takes a boolean parameter and sets the player Turn to true or False
        """
        self._turn = is_turn
    
    def get_pieces(self):
        """
        returns a list of players current pieces
        """
        return self._pieces
    
    def set_color(self, color):
        """
        Takes a color as a parameter and sets the players initial color to the same
        """
        self._color = color
    
    def remove_piece(self, piece):
        """
        Takes a piece, that is to be removed, as a parameter. 
        Removes the piece from the players inventory if blown up
        """
        if piece in self._pieces:
            self._pieces.remove(piece)
    
    def has_king(self):
        """
        returns True if player has King
        """
        for piece in self._pieces:
            if type(piece) == King:
                return True
        return False

    
class Piece():
    """
    Represents a chess piece with board location attribute, allowed movements, and type. Communicates with 
    subclasses representing Chess Piece types. 
    """
    '''
    Currently
    White and Black differentiation is handled at Player level for inventory of each player
    '''
    def __init__(self):
        """
        initializes a chess piece with board location and number of moves
        """
        self._location = ''
        self._type = ''
        self._display = ''
        self._color = ''

    def get_location(self):
        """
        return a chess piece's current location
        """
        return self._location
    
    def set_location(self, square):
        """
        sets the location of a piece
        """
        self._location = square
    
    def get_type(self):
        """
        return piece type 
        """
        return self._type
    
    def get_color(self):
        """
        returns piece color
        """
        return self._color
    
    def set_color(self, color):
        """
        set piece color to white or black
        """
        self._color = color

    def display(self):
        """
        returns unicode to display piece
        """
        return self._display
    
    def translate_square(self,square):
        """
        translates a piece location, such as 'b2', to index/element positions on board and
        returns the indexes for row and column on game board
        """
        columns = "abcdefgh"
        column_num = columns.index(square[0])
        row = 8 - int(square[1])

        return column_num, row
    
class Pawn(Piece):
    """
    Represents a subclass of Pieces for pawns. Communicates with Parent class to initialize 
    object parent class attributes in addition to the num_moves attribute since pawns have different
    moves on the it's first turn.
    """
    def __init__(self, location, unicode):
        """
        Takes a game board location and unicode for graphical representation of piece as parameters.
        Initializes a pawn object with the starting location, num_moves, and type. 
        """
        super().__init__()
        self._location = location
        self._num_moves = 0
        self._type = 'pawn'
        self._display = unicode
    
    def is_valid_move(self, square_1, square_2, game_board):
        """
        Return True if a pawn can move to a given space by looking at requested move, the
        move fits allowed movement pattern, and no obstructing piece exists in path.
        Returns False if any of the above conditions are not met. 
        """
        column_1, row_1 = self.translate_square(square_1)
        column_2, row_2 = self.translate_square(square_2)

        square_2_trans = str(row_2) + str(column_2)

        # spaces moved depending on 1st move or later
        if self._num_moves == 0:
            move = 2
        else:
            move = 1

        # if piece is Black, movement is downward
        if self.get_color() == "Black":
            # if square_2 contains a piece, then set allowed moves
            if game_board[row_2][column_2] != " ":
                # set allowed moves to diagonal squares
                allowed_moves = [str(row_1 + 1) + str(column_1 + 1), str(row_1 + 1) + str(column_1 - 1)]
                # check that square_2 (translated to nums) is in allowed moves
                if square_2_trans in allowed_moves:
                    # increment number of moves for Pawn piece
                    self._num_moves += 1
                    return True
                else:
                    return False
            else:
                # if piece's first move and square_2 doesn't have piece in it
                if move == 2:
                    # set allowed moves to forward only by 1 or 2 spaces
                    allowed_moves = [str(row_1 + move) + str(column_1), str(row_1 + move - 1) + str(column_1)]
                    # check that square_2 (translated to nums) is in allowed moves and path is clear
                    if square_2_trans in allowed_moves and game_board[row_1 + 1][column_1] == " ":
                        self._num_moves += 1
                        return True
                    else:
                        return False
                # not piece's first move, so limited to single space
                else:
                    # set allowed move to single space in current column
                    allowed_moves = [str(row_1 + move) + str(column_1)]
                    # check square_2 is in allowed moves
                    if square_2_trans in allowed_moves:
                        self._num_moves += 1
                        return True
                    else: 
                        return False
        # piece is white, movement is upward
        else:
            # if square_2 contains a piece, then set allowed moves
            if game_board[row_2][column_2] != " ":
                # set allowed moves to diagonal squares
                allowed_moves = [str(row_1 - 1) + str(column_1 + 1), str(row_1 - 1) + str(column_1 - 1)]
                # check that square_2 (translated to nums) is in allowed moves
                if square_2_trans in allowed_moves:
                    self._num_moves += 1
                    return True
                else:
                    return False
            else:
                # if piece's first move and square_2 doesn't have piece in it
                if move == 2:
                    # set allowed moves to current column only by 1 or 2 spaces
                    allowed_moves = [str(row_1 - move) + str(column_1), str(row_1 - move + 1) + str(column_1)]
                    # check that square_2 (translated to nums) is in allowed moves and path is clear
                    if square_2_trans in allowed_moves and game_board[row_1 - 1][column_1] == " ":
                        self._num_moves += 1
                        return True
                    else:
                        return False
                # not piece's first move, so limited to single space
                else:
                    # set allowed move to single space in current column
                    allowed_moves = [str(row_1 - move) + str(column_1)]
                    # check square_2 is in allowed moves
                    if square_2_trans in allowed_moves:
                        self._num_moves += 1
                        return True
                    else: 
                        return False


class Rook(Piece):
    """
    Represents a subclass of Pieces for rooks. Communicates with Parent class to initialize 
    object parent class attributes. Has method for validating requested moves specific to the
    piece type. 
    """
    def __init__(self, location, unicode):
        """
        Takes a game board location and unicode for graphical representation of piece as parameters.
        Initializes a rook object with the starting location and type. 
        """
        super().__init__()
        self._location = location
        self._type = 'rook'
        self._display = unicode
    
    def is_valid_move(self, square_1, square_2, game_board):
        """
        Takes starting square (square_1), end square (square_2), and game_board as parameters. 
        Return True if a rook can move to a given space by looking at requested move, the
        move fits allowed movement pattern of straight up/down/left/right, and no obstructing piece exists in path.
        Returns False if any of the above conditions are not met. 
        """
        column_1, row_1 = self.translate_square(square_1)
        column_2, row_2 = self.translate_square(square_2)

        #square_2_trans = str(row_2) + str(column_2)

        # if requested move is in same column, movement pattern is valid.
        if column_1 == column_2:
            # if square_1 is below square_2, move piece upwards
            if row_1 > row_2:
                row = row_1 - 1
                # for spaces in path, check for obstructing piece, return False if present
                while row > row_2:
                    if game_board[row][column_1] != " ":
                        return False
                    row -= 1
                return True
            else:
                # square_2 is below square_1, move piece downwoard
                row = row_1
                # for spaces in path, check for obstructing piece, return False if present
                while row > row_2:
                    if game_board[row][column_1] != " ":
                        return False
                    row -= 1
                return True
        # if requested move is in same row, movement pattern is valid
        elif row_1 == row_2:
            # if square_1 is less than square_2, piece moves right
            if column_1 < column_2:
                column = column_1 + 1
                # check spaces along path for obstructing pieces, return False if present
                while column < column_2:
                    if game_board[row_1][column] != " ":
                        return False
                    column += 1
                return True
            else:
            # square_1 is more than square_2, piece moves left
                column = column_1
                # check spaces along path for obstructing pieces, return False if present
                while column > column_1:
                    if game_board[row_1][column] != " ":
                        return False
                    column -= 1
                return True
        else:
            return False
        

class Knight(Piece):
    """
    Represents a subclass of Pieces for knights. Communicates with Parent class to initialize 
    object parent class attributes. Has method for validating requested moves specific to the
    piece type. 
    """
    def __init__(self, location, unicode):
        """
        Takes a game board location and unicode for graphical representation of piece as parameters.
        Initializes a knight object with the starting location and type. 
        """
        super().__init__()
        self._location = location
        self._type = 'knight'
        self._display = unicode
    
    def is_valid_move(self, square_1, square_2, game_board):
        """
        Takes starting square (square_1), end square (square_2), and game_board as parameters. 
        Returns True if a knight can move to a given space based on movement pattern and 
        starting square (square_1) and end square (square_2) parameters. Game_board passed
        as parameter for access to board squares. Returns False if destination square does 
        not fit knight movement pattern of L shape. 
        """

        column_1, row_1 = self.translate_square(square_1)
        column_2, row_2 = self.translate_square(square_2)

        # translate square_2 into string
        square_2_trans = str(row_2) + str(column_2)

        # define allowed moves for knights based on starting square and
        # L shape consisting of (2 up/down, +/- 1 over) or (1 up/down, +/- 2 over)
        move_1 = str(row_1 + 2) + str(column_1 + 1)
        move_2 = str(row_1 + 2) + str(column_1 - 1)
        move_3 = str(row_1 - 2) + str(column_1 + 1)
        move_4 = str(row_1 - 2) + str(column_1 - 1)
        move_5 = str(row_1 - 1) + str(column_1 + 2)
        move_6 = str(row_1 - 1) + str(column_1 - 2)
        move_7 = str(row_1 + 1) + str(column_1 + 2)
        move_8 = str(row_1 + 1) + str(column_1 - 2)

        allowed_moves = [move_1, move_2, move_3, move_4, move_5, move_6, move_7, move_8]

        # check that square_2 is in allowed moves list
        if square_2_trans in allowed_moves:
            return True
        else:
            return False
        

class Bishop(Piece):
    """
    Represents a subclass of Pieces for bishops. Communicates with Parent class to initialize 
    object parent class attributes. Will have method that determines diagonal movement pattern.
    """
    def __init__(self, location, unicode):
        """
        Takes a game board location and unicode for graphical representation of piece as parameters.
        Initializes a bishop object with the starting location and type.
        """
        super().__init__()
        self._location = location
        self._type = 'bishop'
        self._display = unicode
    
    def is_valid_move(self, square_1, square_2, game_board):
        """
        Takes starting square (square_1), end square (square_2), and game_board as parameters
        to determine if a Bishop can move to a given space. Returns True if requested move fits piece movement 
        pattern of diagonal path and has no obstructing piece in path, except destination square. Returns False otherwise. 
        """
        column_1, row_1 = self.translate_square(square_1)
        column_2, row_2 = self.translate_square(square_2)

        # translate square_2 into string
        square_2_trans = str(row_2) + str(column_2)
        increment = 1
        up_right_allowed_moves = []
        up_left_allowed_moves = []
        down_right_allowed_moves = []
        down_left_allowed_moves = []

        # create lists of allowed moves based on square_1 location
        while increment < 8:
            if (row_1 - increment > -1) and (column_1 + increment) < 8:
                diag_up_right_move = str(row_1 - increment) + str(column_1 + increment)
                up_right_allowed_moves.append(diag_up_right_move)
            if (row_1 - increment > -1) and (column_1 - increment > -1):
                diag_up_left_move = str(row_1 - increment) + str(column_1 - increment)
                up_left_allowed_moves.append(diag_up_left_move)
            if (row_1 + increment < 8) and (column_1 + increment < 8):
                diag_down_right_move = str(row_1 + increment) + str(column_1 + increment)
                down_right_allowed_moves.append(diag_down_right_move)
            if (row_1 + increment < 8) and (column_1 - increment > -1):
                diag_down_left_move = str(row_1 + increment) + str(column_1 - increment)
                down_left_allowed_moves.append(diag_down_left_move)
            increment += 1

        index = 1
        # if square_2 in up_right moves, then movement pattern is valid. Check that path to square_2 is unobstructed
        if square_2_trans in up_right_allowed_moves:
            while column_1 < column_2 - 1:
                column_1 += 1
                # if piece in space, then path obstructed and return False
                if game_board[row_1 - index][column_1] != " ":
                    return False
                index += 1
            return True
        # if square_2 in up_left moves, then movement pattern is valid. Check that path to square_2 is unobstructed
        elif square_2_trans in up_left_allowed_moves:
            while column_1 > column_2 + 1:
                column_1 -= 1
                # if piece in path, then path obstructed and return False
                if game_board[row_1 - index][column_1] != " ":
                    return False
                index += 1
            return True
        # if square_2 in down_right moves, then movement pattern is valid. Check that path to square_2 is unobstructed
        elif square_2_trans in down_right_allowed_moves:
            while column_1 < column_2 - 1:
                column_1 += 1
                # if piece in space, then path obstructed and return False
                if game_board[row_1 + index][column_1] != " ":
                    return False
                index += 1
            return True
        # if square_2 in down_left moves, then movement pattern is valid. Check that path to square_2 is unobstructed
        elif square_2_trans in down_left_allowed_moves:
            while column_1 > column_2 + 1:
                column_1 -= 1
                # if piece in space, then path obstructed and return False
                if game_board[row_1 + index][column_1] != " ":
                    return False
                index += 1
            return True
        # if square_2 is not in allowed moves lists, return False
        else:
            return False
        

class King(Piece):
    """
    Represents a subclass of Pieces for King. Communicates with Parent class to initialize 
    object parent class attributes. Will have method for determining movement pattern. 
    """
    def __init__(self, location, unicode):
        """
        Takes a game board location and unicode for graphical representation of piece as parameters. 
        Initializes a king object with the starting location and type.
        """
        super().__init__()
        self._location = location
        self._type = 'King'
        self._display = unicode
    
    def is_valid_move(self, square_1, square_2, game_board):
        """
        Takes starting square (square_1), end square (square_2), and game_board as parameters
        to determine if a King can move to a given space. Returns True if requested move fits piece movement 
        pattern of single adjacent space and has no piece in destination square. Returns False otherwise. 
        """
        column_1, row_1 = self.translate_square(square_1)
        column_2, row_2 = self.translate_square(square_2)

        # translate square_2 into string
        square_2_trans = str(row_2) + str(column_2)

        # King cannot capture, so if piece is in square_2, return False
        if game_board[row_2][column_2] != " ":
            return False
        
        # determine allowed moves
        allowed_moves = []
        increment = 0

        # add spaces to the right and to the left of square_1 as valid moves if not off board
        if increment == 0:
            if column_1 - 1 > -1:
                allowed_moves.append((str(row_1) + str(column_1 - 1)))
            if column_1 + 1 < 8:
                allowed_moves.append(str(row_1) + str(column_1 + 1))
            increment += 1

        # add adjacent spaces in row above square_1 as valid moves if not off board
        if (row_1 - 1 > -1):
            straight_up_move = str(row_1 - increment) + str(column_1)
            allowed_moves.append(straight_up_move)
            if (column_1 - increment) > -1:
                diag_up_right_move = str(row_1 - increment) + str(column_1 + increment)
                allowed_moves.append(diag_up_right_move)
            if (column_1 - increment) > -1:
                diag_up_left_move = str(row_1 - increment) + str(column_1 - increment)
                allowed_moves.append(diag_up_left_move)
        
        # add adjance spaces in row below square_1 as valid moves if not off board
        if (row_1 + 1 < 8):
            straight_down_move = str(row_1 + increment) + str(column_1)
            allowed_moves.append(straight_down_move)
            if (column_1 + increment < 8):
                diag_down_right_move = str(row_1 + increment) + str(column_1 + increment)
                allowed_moves.append(diag_down_right_move)
            if (column_1 - increment > -1):
                diag_down_left_move = str(row_1 + increment) + str(column_1 - increment)
                allowed_moves.append(diag_down_left_move)
        
        # check that square_2 is in set of valid moves
        if square_2_trans in allowed_moves:
            return True
        else:
            return False


class Queen(Piece):
    """
    Represents a subclass of Pieces for Queens. Communicates with Parent class to initialize 
    object parent class attributes. Will have method to determine movement pattern.
    """
    def __init__(self, location, unicode):
        """
        Takes a game board location and unicode for graphical representation of piece as parameters. 
        Initializes a Queen object with the starting location and type.
        """
        super().__init__()
        self._location = location
        self._type = 'Queen'
        self._display = unicode
    
    def is_valid_move(self, square_1, square_2, game_board):
        """
        Takes starting square (square_1), end square (square_2), and game_board as parameters
        to determine if a Queen can move to a given space. Returns True if requested move fits piece movement 
        pattern of diagonal or straight up/down/left/right and has no obstructing piece along path. Returns False otherwise. 
        """
        column_1, row_1 = self.translate_square(square_1)
        column_2, row_2 = self.translate_square(square_2)

        # translate square_2 into string
        square_2_trans = str(row_2) + str(column_2)

        increment = 1
        up_right_allowed_moves = []
        up_left_allowed_moves = []
        down_right_allowed_moves = []
        down_left_allowed_moves = []

        # create lists of allowed moves on board based on square_1 location
        while increment < 8:
            if (row_1 - increment > -1) and (column_1 + increment) < 8:
                diag_up_right_move = str(row_1 - increment) + str(column_1 + increment)
                up_right_allowed_moves.append(diag_up_right_move)
            if (row_1 - increment > -1) and (column_1 - increment > -1):
                diag_up_left_move = str(row_1 - increment) + str(column_1 - increment)
                up_left_allowed_moves.append(diag_up_left_move)
            if (row_1 + increment < 8) and (column_1 + increment < 8):
                diag_down_right_move = str(row_1 + increment) + str(column_1 + increment)
                down_right_allowed_moves.append(diag_down_right_move)
            if (row_1 + increment < 8) and (column_1 - increment > -1):
                diag_down_left_move = str(row_1 + increment) + str(column_1 - increment)
                down_left_allowed_moves.append(diag_down_left_move)
            increment += 1

        index = 1
        # if square_2 in up_right moves, then movement pattern is valid. Check that path to square_2 is unobstructed
        if square_2_trans in up_right_allowed_moves:
            while column_1 < column_2 - 1:
                column_1 += 1
                # if piece in space, then path obstructed and return False
                if game_board[row_1 - index][column_1] != " ":
                    return False
                index += 1
            return True
        # if square_2 in up_left moves, then movement pattern is valid. Check that path to square_2 is unobstructed
        elif square_2_trans in up_left_allowed_moves:
            while column_1 > column_2 + 1:
                column_1 -= 1
                # if piece in path, then path obstructed and return False
                if game_board[row_1 - index][column_1] != " ":
                    return False
                index += 1
            return True
        # if square_2 in down_right moves, then movement pattern is valid. Check that path to square_2 is unobstructed
        elif square_2_trans in down_right_allowed_moves:
            while column_1 < column_2 - 1:
                column_1 += 1
                # if piece in space, then path obstructed and return False
                if game_board[row_1 + index][column_1] != " ":
                    return False
                index += 1
            return True
        # if square_2 in down_left moves, then movement pattern is valid. Check that path to square_2 is unobstructed
        elif square_2_trans in down_left_allowed_moves:
            while column_1 > column_2 + 1:
                column_1 -= 1
                # if piece in space, then path obstructed and return False
                if game_board[row_1 + index][column_1] != " ":
                    return False
                index += 1
            return True
    
        # if move is not diagonal, check that move is straight (up, down, left, right) and not obstructed
        # if requested move is in same column, movement pattern is valid.
        if column_1 == column_2:
            # if square_1 is below square_2, move piece upwards
            if row_1 > row_2:
                row = row_1 - 1
                # for spaces in path, check for obstructing piece, return False if present
                while row > row_2:
                    if game_board[row][column_1] != " ":
                        return False
                    row -= 1
                return True
            else:
                # square_2 is below square_1, move piece downwoard
                row = row_1
                # for spaces in path, check for obstructing piece, return False if present
                while row > row_2:
                    if game_board[row][column_1] != " ":
                        return False
                    row -= 1
                return True
        # if requested move is in same row, movement pattern is valid
        elif row_1 == row_2:
            # if square_1 is less than square_2, piece moves right
            if column_1 < column_2:
                column = column_1 + 1
                # check spaces along path for obstructing pieces, return False if present
                while column < column_2:
                    if game_board[row_1][column] != " ":
                        return False
                    column += 1
                return True
            else:
            # square_1 is more than square_2, piece moves left
                column = column_1
                # check spaces along path for obstructing pieces, return False if present
                while column > column_1:
                    if game_board[row_1][column] != " ":
                        return False
                    column -= 1
                return True
        
        # requested move is not diagonal nor straight, nor in allowed moves, so movement pattern not valid
        return False


if __name__ == "__main__":
    # short demo game
    game = ChessVar()
    game.print_board()
    for start, end in [("e2", "e4"), ("d7", "d5"), ("e4", "d5")]:
        print(f"\nMove {start} -> {end}: {game.make_move(start, end)}")
    game.print_board()
    print("Game state:", game.get_game_state())
