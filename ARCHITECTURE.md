# Strands Puzzle Architecture

## Overview
A web-based implementation of the NYT Strands word puzzle game. Features include:
- 6x8 letter grid with themed word discovery
- Spangram (challenge word) that touches two opposite sides
- Non-theme words that unlock hints every 3 found
- Words formed by adjacent letters in any direction

## Module Structure

### `/board.py`
**Responsibility**: Manages the 6x8 grid of letters

**Key Components**:
- `Board` class: encapsulates the grid state
- `Position` dataclass: (row, col) coordinates
- Grid initialization and validation
- Adjacent position calculation (8 directions)

**Interfaces**:
- `Board.get_letter(pos)`: Get letter at position
- `Board.is_valid_position(pos)`: Validate position bounds
- `Board.get_adjacent(pos)`: Get all adjacent positions
- `Board.to_matrix()`: Return 2D list for UI rendering

### `/word_finder.py`
**Responsibility**: Path finding and word validation logic

**Key Components**:
- Path finding algorithm for word validation
- Direction tracking for word formation
- Word validation against dictionary

**Interfaces**:
- `find_paths(board, word)`: Find all paths forming a word
- `validate_path(board, path)`: Validate path is legal (adjacent cells)
- `get_all_words_from_positions(board, positions)`: Generate words from a start point

### `/game_manager.py`
**Responsibility**: Game state and theme word management

**Key Components**:
- `GameState` class: tracks found words, current selection, game status
- Theme word list and spangram
- Win condition checking

**Interfaces**:
- `GameState.add_found_word(word)`: Mark word as found
- `GameState.is_theme_word(word)`: Check if word is a theme word
- `GameState.is_spangram(word)`: Check if word is the spangram
- `GameState.is_complete()`: Check if board is fully filled

### `/hint_system.py`
**Responsibility**: Tracks non-theme words and unlocks hints

**Key Components**:
- Non-theme word tracking
- Hint counter (every 3 words unlocks a hint)

**Interfaces**:
- `HintSystem.add_non_theme_word(word)`: Record non-theme word
- `HintSystem.get_hint_count()`: Get number of hints unlocked
- `HintSystem.is_hint_available()`: Check if any hints ready

### `/ui.py`
**Responsibility**: Frontend with HTML/CSS/JS interactivity

**Key Components**:
- Grid rendering with cell selection
- Word selection highlighting (blue for theme, yellow for spangram)
- UI controls (hint button, reset, etc.)
- Mobile-friendly responsive design

**Interfaces**:
- `init_game(game_state)`: Initialize UI from game state
- `render_grid(board, selections, found_words)`: Render board with highlights
- `handle_cell_click(pos)`: Process user cell selection
- `handle_submit_word()`: Submit current selection

### `/main.py`
**Responsibility**: Application entry point with sample data

**Key Components**:
- Sample theme words and spangram for a puzzle
- Game initialization
- Simple server setup for local testing

## Data Flow

```
main.py
  ├── Creates Game with theme words, spangram, board
  ├── Initializes GameState and HintSystem
  └── UI renders board and handles user input

user interaction
  ├── Selects cells (forms path)
  └── Submits word

game_manager.py
  ├── Validates word
  ├── Updates found_words
  └── Checks win condition

hint_system.py
  ├── Tracks non-theme words
  └── Unlocks hints every 3 words

ui.py
  └── Updates display based on new state
```

## File Dependencies

```
main.py imports:
  - board, word_finder, game_manager, hint_system, ui

board.py standalone (no internal dependencies)

word_finder.py imports:
  - board (uses Board class)

game_manager.py imports:
  - board (uses Board class)
  - word_finder (validates paths)

hint_system.py standalone (no internal dependencies)

ui.py imports:
  - game_manager (uses GameState)
  - hint_system (uses HintSystem)
```

## Win Conditions
1. All theme words found
2. Board is completely filled (all cells part of some word)

## Notes
- Words can change direction mid-word (connected adjacent cells)
- No overlapping words - board must be fully partitioned
- Spangram touches two opposite sides of the 6x8 grid
