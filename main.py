"""Main entry point for the Strands puzzle app with sample game data."""

from board import Board, Position
from word_finder import find_paths, validate_path, get_all_words_from_positions
from hint_system import HintSystem


def create_sample_board() -> Board:
    """Create a sample 6x8 board with initial letters."""
    letters = [
        'S', 'T', 'R', 'A', 'N', 'D', 'S', 'X',
        'X', 'X', 'X', 'X', 'X', 'X', 'X', 'X',
        'X', 'X', 'X', 'X', 'X', 'X', 'X', 'X',
        'X', 'X', 'X', 'X', 'X', 'X', 'X', 'X',
        'X', 'X', 'X', 'X', 'X', 'X', 'X', 'X',
        'X', 'X', 'X', 'X', 'X', 'X', 'X', 'X',
    ]
    return Board(letters)


def create_sample_game() -> dict:
    """Create sample game data including board, theme words, and spangrams."""
    board = create_sample_board()
    
    game_data = {
        'board': board,
        'theme_words': ['STRANDS', 'PUZZLE', 'GAME'],
        'spangrams': ['SPANGRAM'],
        'found_words': [],
        'hint_system': HintSystem(),
    }
    
    return game_data


def validate_word(board: Board, word: str, paths: list[list[Position]]) -> bool:
    """
    Validate that a word can be found on the board.
    
    Args:
        board: The game board.
        word: The word to validate.
        paths: Pre-computed paths for the word.
    
    Returns:
        True if the word is valid, False otherwise.
    """
    if not paths:
        return False
    
    for path in paths:
        if validate_path(board, path):
            return True
    return False


def main() -> None:
    """Main entry point demonstrating the game functionality."""
    print("NYT Strands Puzzle - Sample Game")
    print("=" * 40)
    
    game = create_sample_game()
    board = game['board']
    
    print(f"\nBoard size: {board.ROWS}x{board.COLS}")
    print(f"Theme words: {game['theme_words']}")
    print(f"Spangrams: {game['spangrams']}")
    
    print("\nBoard grid:")
    matrix = board.to_matrix()
    for row in matrix:
        print(' '.join(row))
    
    print("\nValidating sample words:")
    
    for word in ['STRANDS', 'PUZZLE', 'GAME']:
        paths = find_paths(board, word)
        is_valid = validate_word(board, word, paths)
        print(f"  {word}: {'VALID' if is_valid else 'INVALID'} ({len(paths)} paths found)")
    
    hint_system = game['hint_system']
    print(f"\nInitial hint count: {hint_system.get_hint_count()}")
    
    hint_system.add_non_theme_word('FIRST')
    hint_system.add_non_theme_word('SECOND')
    hint_system.add_non_theme_word('THIRD')
    print(f"After 3 non-theme words: {hint_system.get_hint_count()} hint(s) available")
    print(f"Hint available: {hint_system.is_hint_available()}")


if __name__ == '__main__':
    main()
