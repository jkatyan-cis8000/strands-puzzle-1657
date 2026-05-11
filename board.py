"""Board module for Strands puzzle - 6x8 grid management."""

from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class Position:
    """Represents a position on the board with row and column coordinates."""
    row: int
    col: int


class Board:
    """Manages the 6x8 grid for the Strands puzzle."""
    
    ROWS = 6
    COLS = 8
    
    def __init__(self, letters: list[str]):
        """
        Initialize the board with letters.
        
        Args:
            letters: List of 48 letters (6 rows × 8 cols), filled row by row.
        
        Raises:
            ValueError: If letters list doesn't contain exactly 48 items.
        """
        if len(letters) != self.ROWS * self.COLS:
            raise ValueError(f"Expected {self.ROWS * self.COLS} letters, got {len(letters)}")
        self._grid = letters[:]
    
    def get_letter(self, pos: Position) -> Optional[str]:
        """
        Get the letter at the given position.
        
        Args:
            pos: Position object with row and col.
        
        Returns:
            The letter at the position, or None if position is invalid.
        """
        if not self.is_valid_position(pos):
            return None
        idx = pos.row * self.COLS + pos.col
        return self._grid[idx]
    
    def is_valid_position(self, pos: Position) -> bool:
        """
        Check if the position is within the board bounds.
        
        Args:
            pos: Position object with row and col.
        
        Returns:
            True if the position is valid, False otherwise.
        """
        return (0 <= pos.row < self.ROWS and 0 <= pos.col < self.COLS)
    
    def get_adjacent(self, pos: Position) -> list[Position]:
        """
        Get all valid adjacent positions (8-directional: horizontal, vertical, diagonal).
        
        Args:
            pos: Center position to find neighbors for.
        
        Returns:
            List of valid adjacent Position objects.
        """
        adjacent_positions = []
        for dr in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                if dr == 0 and dc == 0:
                    continue
                new_row = pos.row + dr
                new_col = pos.col + dc
                new_pos = Position(new_row, new_col)
                if self.is_valid_position(new_pos):
                    adjacent_positions.append(new_pos)
        return adjacent_positions
    
    def to_matrix(self) -> list[list[str]]:
        """
        Convert the board to a 2D matrix representation.
        
        Returns:
            6x8 list of lists containing the letters.
        """
        matrix = []
        for row in range(self.ROWS):
            start = row * self.COLS
            end = start + self.COLS
            matrix.append(self._grid[start:end])
        return matrix
