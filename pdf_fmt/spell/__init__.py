"""Locale checks and spelling backends."""

from typing import Any, Dict, List, Tuple

from pdf_fmt.core import NON_ALPHA_PATTERN, preserve_case, tokenize_text

from .english import variant_candidate
from .locale import locale_dictionary, normalize_locale


def enforce_spelling(
    text: str, locale: str, ignore_list: List[str], apply_variant: bool = True
) -> str:
    """Enforces the variant spelling for English locales and preserves case."""
    resolved = normalize_locale(locale)
    if not apply_variant or resolved not in ('en-US', 'en-GB'):
        return text

    ignore_set = {item.lower() for item in ignore_list}

    def process_word(word: str) -> str:
        clean_word = NON_ALPHA_PATTERN.sub('', word)
        if not clean_word:
            return word

        lookup = clean_word.lower()
        if lookup in ignore_set:
            return word

        candidate = variant_candidate(lookup, resolved)
        if not candidate:
            return word

        converted = preserve_case(clean_word, candidate, resolved)
        return word.replace(clean_word, converted, 1)

    return "".join(
        token if token.isspace() else process_word(token)
        for token in tokenize_text(text)
    )


def locale_checks(config: Dict[str, Any]) -> Tuple[str, List[str]]:
    """Returns the validated locale and its per-locale ignore list."""
    spelling = config.get('filters', {}).get('linting', {}).get('spelling', {})
    locale = normalize_locale(spelling.get('enforce_locale', 'en-US'))
    return locale, locale_dictionary(config, locale)
