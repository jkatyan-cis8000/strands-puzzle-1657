"""Word finder module - path finding and word validation logic."""

from typing import Optional

from board import Board, Position


def validate_path(board: Board, path: list[Position]) -> bool:
    """
    Validate that a path forms a valid word path on the board.
    
    A valid path must:
    - Be non-empty
    - Have consecutive positions that are adjacent (8-directional)
    - Not revisit the same position
    
    Args:
        board: The Board object to validate against.
        path: List of Position objects representing the path.
    
    Returns:
        True if the path is valid, False otherwise.
    """
    if not path:
        return False
    
    if len(path) == 1:
        return board.is_valid_position(path[0])
    
    visited = set()
    for i, pos in enumerate(path):
        if not board.is_valid_position(pos):
            return False
        if pos in visited:
            return False
        visited.add(pos)
        
        if i > 0:
            prev_pos = path[i - 1]
            adjacent = board.get_adjacent(prev_pos)
            if pos not in adjacent:
                return False
    
    return True


def get_all_words_from_positions(board: Board, positions: list[Position]) -> str:
    """
    Extract the word formed by traversing a list of positions.
    
    Args:
        board: The Board object containing letters.
        positions: List of Position objects to traverse.
    
    Returns:
        The concatenated string of letters at the given positions.
    """
    return ''.join(board.get_letter(pos) for pos in positions)


def find_paths(board: Board, word: str) -> list[list[Position]]:
    """
    Find all possible paths on the board that form the given word.
    
    Words can change direction mid-word (e.g., go right then down).
    This uses backtracking to explore all valid paths.
    
    Args:
        board: The Board object to search on.
        word: The target word to find.
    
    Returns:
        List of all valid paths (each path is a list of Positions).
    """
    if not word:
        return []
    
    all_paths = []
    start_positions = []
    
    for row in range(board.ROWS):
        for col in range(board.COLS):
            pos = Position(row, col)
            if board.get_letter(pos) == word[0]:
                start_positions.append(pos)
    
    for start_pos in start_positions:
        paths = _find_paths_recursive(board, word, [start_pos], {start_pos})
        all_paths.extend(paths)
    
    return all_paths


def _find_paths_recursive(
    board: Board,
    word: str,
    current_path: list[Position],
    visited: set[Position]
) -> list[list[Position]]:
    """
    Recursive helper for find_paths using backtracking.
    
    Args:
        board: The Board object to search on.
        word: Remaining portion of the word to match.
        current_path: Current path being built.
        visited: Set of already visited positions in current path.
    
    Returns:
        List of valid paths that complete the word.
    """
    if len(current_path) == len(word):
        if word == get_all_words_from_positions(board, current_path):
            return [current_path[:]]
        return []
    
    if not word.startswith(get_all_words_from_positions(board, current_path)):
        return []
    
    last_pos = current_path[-1]
    adjacent_positions = board.get_adjacent(last_pos)
    
    results = []
    for next_pos in adjacent_positions:
        if next_pos in visited:
            continue
        
        expected_char = word[len(current_path)]
        if board.get_letter(next_pos) == expected_char:
            current_path.append(next_pos)
            visited.add(next_pos)
            
            results.extend(
                _find_paths_recursive(board, word, current_path, visited)
            )
            
            current_path.pop()
            visited.remove(next_pos)
    
    return results
