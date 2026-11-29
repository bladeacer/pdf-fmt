"""English variant pairs from codespell and curated overrides."""

from functools import lru_cache
from importlib.resources import files
from typing import Dict, Tuple

TO_BRITISH = {
    "localization": "localisation",
    "localize": "localise",
    "localized": "localised",
    "organize": "organise",
    "analyze": "analyse",
    "behavior": "behaviour",
}
TO_AMERICAN = {british: american for american, british in TO_BRITISH.items()}
PAIR_FILE = 'dictionary_en-GB_to_en-US.txt'
DATA_ERROR = "Error: 'codespell' package data is required for spelling."


@lru_cache(maxsize=1)
def _codespell_pairs() -> Dict[str, str]:
    """Reads the en-GB to en-US pairs shipped with codespell."""
    try:
        resource = files('codespell_lib').joinpath('data', PAIR_FILE)
        text = resource.read_text(encoding='utf-8')
    except (ModuleNotFoundError, OSError) as error:
        raise RuntimeError(DATA_ERROR) from error

    pairs: Dict[str, str] = {}
    for line in text.splitlines():
        if '->' not in line:
            continue
        british, american = (part.strip().lower() for part in line.split('->', 1))
        pairs[british] = american
    return pairs


@lru_cache(maxsize=1)
def variant_pairs() -> Tuple[Dict[str, str], Dict[str, str]]:
    """Returns lowercase to-US and to-GB maps, with curated overrides."""
    to_us = dict(_codespell_pairs())
    to_us.update(TO_AMERICAN)
    to_gb = {american: british for british, american in to_us.items()}
    to_gb.update(TO_BRITISH)
    return to_us, to_gb
