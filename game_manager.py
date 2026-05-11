"""Game state management for NYT Strands puzzle."""

from dataclasses import dataclass, field
from typing import Optional


@dataclass
class GameState:
    """Tracks the current state of a Strands game.
    
    Attributes:
        found_words: List of words found by the player
        theme_words: List of all theme words for the puzzle
        spangrams: List of spangrams found (words using all 6 columns)
        found_spangrams: Set of spangrams already found
    """
    found_words: list[str] = field(default_factory=list)
    theme_words: list[str] = field(default_factory=list)
    spangrams: list[str] = field(default_factory=list)
    found_spangrams: set[str] = field(default_factory=set)
    
    def add_found_word(self, word: str) -> bool:
        """Add a word to found words if not already found.
        
        Args:
            word: The word to add
            
        Returns:
            True if word was newly found, False if already existed
        """
        word_upper = word.upper()
        if word_upper in self.found_words:
            return False
        self.found_words.append(word_upper)
        return True
    
    def is_theme_word(self, word: str) -> bool:
        """Check if a word is one of the theme words.
        
        Args:
            word: Word to check
            
        Returns:
            True if word is a theme word
        """
        return word.upper() in [w.upper() for w in self.theme_words]
    
    def is_spangram(self, word: str) -> bool:
        """Check if a word is one of the spangrams.
        
        Args:
            word: Word to check
            
        Returns:
            True if word is a spangram
        """
        return word.upper() in [w.upper() for w in self.spangrams]
    
    def is_complete(self) -> bool:
        """Check if all theme words and spangrams have been found.
        
        Returns:
            True if game is complete
        """
        theme_set = {w.upper() for w in self.theme_words}
        spangram_set = {w.upper() for w in self.spangrams}
        found_set = {w.upper() for w in self.found_words}
        
        return theme_set.issubset(found_set) and spangram_set.issubset(found_set)
    
    def get_found_theme_words(self) -> list[str]:
        """Get list of found theme words.
        
        Returns:
            List of theme words that have been found
        """
        return [w for w in self.found_words if self.is_theme_word(w)]
    
    def get_found_spangrams(self) -> list[str]:
        """Get list of found spangrams.
        
        Returns:
            List of spangrams that have been found
        """
        return [w for w in self.found_words if self.is_spangram(w)]
