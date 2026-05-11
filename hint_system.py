"""Hint system module - tracks non-theme words and unlocks hints."""

from dataclasses import dataclass, field


@dataclass
class HintSystem:
    """Tracks non-theme words found and manages hint unlocking."""
    
    _non_theme_words: set[str] = field(default_factory=set)
    _hint_count: int = 0
    _hint_unlock_threshold: int = 3
    
    def add_non_theme_word(self, word: str) -> bool:
        """
        Add a non-theme word to the tracker.
        
        Unlocks a hint every 3 non-theme words found.
        
        Args:
            word: The non-theme word found.
        
        Returns:
            True if a new word was added (wasn't already tracked), False otherwise.
        """
        if word.lower() in self._non_theme_words:
            return False
        
        self._non_theme_words.add(word.lower())
        self._check_and_unlock_hint()
        return True
    
    def get_hint_count(self) -> int:
        """
        Get the total number of hints unlocked.
        
        Returns:
            Number of hints available.
        """
        return self._hint_count
    
    def is_hint_available(self) -> bool:
        """
        Check if a hint is currently available.
        
        Returns:
            True if at least one hint has been unlocked, False otherwise.
        """
        return self._hint_count > 0
    
    def _check_and_unlock_hint(self) -> bool:
        """
        Check if a hint should be unlocked based on non-theme word count.
        
        Returns:
            True if a hint was unlocked, False otherwise.
        """
        if len(self._non_theme_words) % self._hint_unlock_threshold == 0:
            self._hint_count += 1
            return True
        return False
    
    def get_non_theme_word_count(self) -> int:
        """
        Get the total count of unique non-theme words found.
        
        Returns:
            Number of unique non-theme words tracked.
        """
        return len(self._non_theme_words)
    
    def reset(self) -> None:
        """Reset all tracking data."""
        self._non_theme_words.clear()
        self._hint_count = 0
