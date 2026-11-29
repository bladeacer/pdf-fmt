"""English spelling overrides and safe variant selection."""

from typing import Optional

from .dictionaries import valid_in
from .variant_data import variant_pairs


def variant_candidate(word: str, locale: str) -> Optional[str]:
    """Returns a target variant only when OS dictionaries allow it."""
    to_us, to_gb = variant_pairs()
    candidate = (to_us if locale == 'en-US' else to_gb).get(word)
    if not candidate or candidate == word:
        return None
    if valid_in(locale, word) is True and valid_in(locale, candidate) is False:
        return None
    return candidate
