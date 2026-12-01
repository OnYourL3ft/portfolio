# Atomic Chess

**Course:** CS 162, Introduction to Computer Science II (Spring 2024), portfolio project · **Language:** Python

A playable implementation of **Atomic Chess**, a chess variant where every capture causes an explosion. The capturing piece, the captured piece and every non-pawn piece on the surrounding eight squares are removed from the board. A player wins by blowing up the opponent's king. There's no check or checkmate, and pawns can't be promoted.

## Design

The game is built around object-oriented design with about 1,000 lines of Python:

- **`ChessVar`** manages the board, turns, move validation, explosions and the game state (`UNFINISHED`, `WHITE_WON`, `BLACK_WON`).
- **`Player`** tracks each side's turn and remaining pieces.
- **`Piece`** is the base class, with a subclass for each piece (`Pawn`, `Rook`, `Knight`, `Bishop`, `Queen`, `King`). Each subclass uses polymorphism to implement its own `is_valid_move`, including checks for pieces blocking the path.
- **Explosion logic** (`get_pieces_in_blast_zone`, `blow_up`) works out the 3×3 blast area around a capture and removes the affected pieces from the board and from each player's inventory.
- **Rule enforcement:** the game rejects captures that would blow up both kings, captures made by a king, moves out of turn, moves onto your own pieces, off-board squares and any move after the game ends.

## How to run

```bash
python ChessVar.py
```

This plays a short demo game and prints the board, which is drawn with Unicode chess symbols. In the demo, the capture on d5 blows up both pawns. To play your own game:

```python
from ChessVar import ChessVar

game = ChessVar()
game.make_move("e2", "e4")   # returns True if the move is legal
game.print_board()
game.get_game_state()        # "UNFINISHED", "WHITE_WON" or "BLACK_WON"
```
