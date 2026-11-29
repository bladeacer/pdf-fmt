"""Pure-Python access to OS spellcheck dictionaries."""

import os
import warnings
from functools import lru_cache
from pathlib import Path
from typing import Any, Callable, FrozenSet, Optional

DICT_DIRS = (
    '/usr/share/hunspell',
    '/usr/share/myspell',
    '/usr/share/myspell/dicts',
    '/usr/share/aspell',
    '/usr/lib/aspell',
    os.path.expanduser('~/.local/share/hunspell'),
    '/Library/Spelling',
)
DICT_NAMES = {'en-US': ('en_US', 'en-US'), 'en-GB': ('en_GB', 'en-GB')}


def _hunspell_dictionary(path: str) -> Any:
    """Loads a spylls dictionary without its file-handle warnings."""
    from spylls.hunspell import Dictionary

    with warnings.catch_warnings():
        warnings.simplefilter('ignore', ResourceWarning)
        return Dictionary.from_files(path)


def _word_list(path: Path) -> FrozenSet[str]:
    """Reads a Hunspell or aspell word list without native bindings."""
    words = set()
    with path.open(encoding='utf-8', errors='replace') as source:
        for index, line in enumerate(source):
            if index == 0 and line.strip().isdigit():
                continue
            word = line.split('/', 1)[0].strip().lower()
            if word:
                words.add(word)
    return frozenset(words)


@lru_cache(maxsize=4)
def _os_lookup(locale: str) -> Optional[Callable[[str], bool]]:
    """Uses OS Hunspell files, then plain word lists, for a locale."""
    if locale not in DICT_NAMES:
        return None

    for name in DICT_NAMES[locale]:
        for directory in DICT_DIRS:
            base = Path(directory) / name
            affix = base.with_suffix('.aff')
            words = base.with_suffix('.dic')
            if affix.is_file() and words.is_file():
                return _hunspell_dictionary(str(base)).lookup
            if words.is_file():
                known = _word_list(words)
                return lambda word: word.lower() in known
    return None


@lru_cache(maxsize=2)
def _bundled_lookup(locale: str) -> Optional[Callable[[str], bool]]:
    """Uses the en_US dictionary bundled with spylls as a fallback."""
    if locale != 'en-US':
        return None
    return _hunspell_dictionary('en_US').lookup


@lru_cache(maxsize=128)
def valid_in(locale: str, word: str) -> Optional[bool]:
    """Reports if a word is valid in a locale, or None with no dictionary."""
    lookup = _os_lookup(locale) or _bundled_lookup(locale)
    return bool(lookup(word)) if lookup else None
