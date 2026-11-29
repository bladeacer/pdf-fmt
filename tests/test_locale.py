import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from pdf_fmt.spell import dictionaries as dictionary_module
from pdf_fmt.spell import enforce_spelling, locale_checks
from pdf_fmt.spell.english import variant_candidate
from pdf_fmt.spell.locale import (
    auto_apply_categories,
    auto_locale,
    detect_script,
    normalize_locale,
)
from pdf_fmt.spell.variant_data import variant_pairs


class TestLocaleValidation(unittest.TestCase):

    def test_normalize_locale(self):
        self.assertEqual(normalize_locale("EN-us"), "en-US")
        self.assertEqual(normalize_locale(" zh-hk "), "zh-HK")
        self.assertEqual(normalize_locale("off"), "off")

    def test_legacy_values_are_rejected(self):
        for value in ("en-UK", "none"):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    normalize_locale(value)

    def test_unsupported_values_are_rejected(self):
        with self.assertRaises(ValueError):
            normalize_locale("fr-FR")

    def test_script_detection(self):
        self.assertEqual(detect_script("简体中文"), "hans")
        self.assertEqual(detect_script("繁體中文"), "hant")
        self.assertEqual(detect_script("简体繁體"), "mixed")
        self.assertEqual(detect_script("plain text"), "latin")

    def test_auto_locale(self):
        self.assertEqual(auto_locale("off", "简体中文", True), "zh-CN")
        self.assertEqual(auto_locale("en-US", "繁體中文", True), "zh-TW")
        self.assertEqual(auto_locale("off", "简体中文", False), "off")

    def test_auto_apply_categories(self):
        config = {"filters": {"linting": {"auto_apply": {"grammar": True}}}}
        self.assertEqual(
            auto_apply_categories(config),
            {"variant": True, "grammar": True, "style": False},
        )


class TestCuratedSpelling(unittest.TestCase):

    def test_curated_map(self):
        with patch('pdf_fmt.spell.english.valid_in', return_value=None):
            self.assertEqual(variant_candidate('localization', 'en-GB'), 'localisation')
            self.assertEqual(variant_candidate('localisation', 'en-US'), 'localization')

    def test_curated_map_fills_upstream_gap(self):
        self.assertEqual(
            enforce_spelling("Localization and localization.", "en-GB", []),
            "Localisation and localisation.",
        )

    def test_locale_checks_uses_per_locale_dictionary(self):
        config = {
            "filters": {
                "linting": {
                    "spelling": {
                        "enforce_locale": "en-GB",
                        "ignore_locale_strings": {
                            "en-GB": ["localization"],
                            "en-US": [],
                        },
                    }
                }
            }
        }
        self.assertEqual(locale_checks(config), ("en-GB", ["localization"]))


class TestEnglishVariantData(unittest.TestCase):

    def test_problem_words_stay_unchanged(self):
        text = "Filter, connection and categorical data."
        for locale in ("en-GB", "en-US"):
            with self.subTest(locale=locale):
                self.assertEqual(enforce_spelling(text, locale, []), text)
                for word in ("filter", "connection", "categorical"):
                    self.assertIsNone(variant_candidate(word, locale))

    def test_pair_data_has_no_breame_artifacts(self):
        to_us, to_gb = variant_pairs()
        self.assertEqual(to_us.get('colour'), 'color')
        self.assertEqual(to_gb.get('color'), 'colour')
        self.assertNotIn('philtre', to_gb)
        self.assertNotIn('connexion', to_gb)

    def test_curated_override_applies_without_a_dictionary(self):
        with patch('pdf_fmt.spell.english.valid_in', return_value=None):
            self.assertEqual(variant_candidate('localization', 'en-GB'), 'localisation')

    def test_os_dictionary_blocks_an_unknown_target(self):
        def valid(_locale, word):
            return word == 'color'

        with patch('pdf_fmt.spell.english.valid_in', side_effect=valid):
            self.assertIsNone(variant_candidate('color', 'en-GB'))


class TestOsDictionaries(unittest.TestCase):

    def setUp(self):
        dictionary_module._os_lookup.cache_clear()
        dictionary_module._bundled_lookup.cache_clear()
        dictionary_module.valid_in.cache_clear()
        self.addCleanup(dictionary_module._os_lookup.cache_clear)
        self.addCleanup(dictionary_module._bundled_lookup.cache_clear)
        self.addCleanup(dictionary_module.valid_in.cache_clear)

    def test_plain_word_list_is_read_without_native_bindings(self):
        with tempfile.TemporaryDirectory() as tmp:
            word_list = Path(tmp) / 'en_GB.dic'
            word_list.write_text('2\ncolour/MS\nfilter\n', encoding='utf-8')
            with patch.object(dictionary_module, 'DICT_DIRS', (tmp,)):
                self.assertTrue(dictionary_module.valid_in('en-GB', 'colour'))
                self.assertTrue(dictionary_module.valid_in('en-GB', 'filter'))
                self.assertFalse(dictionary_module.valid_in('en-GB', 'philtre'))

    def test_os_hunspell_files_use_spylls_lookup(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp) / 'en_US'
            base.with_suffix('.aff').write_text('SET UTF-8\n', encoding='utf-8')
            base.with_suffix('.dic').write_text(
                '2\ncolor\ncolour\n', encoding='utf-8'
            )
            with patch.object(dictionary_module, 'DICT_DIRS', (tmp,)):
                self.assertTrue(dictionary_module.valid_in('en-US', 'color'))
                self.assertFalse(dictionary_module.valid_in('en-US', 'philtre'))

    def test_bundled_en_us_dictionary_is_a_fallback(self):
        with patch.object(dictionary_module, '_os_lookup', return_value=None):
            self.assertTrue(dictionary_module.valid_in('en-US', 'color'))
            self.assertFalse(dictionary_module.valid_in('en-US', 'colour'))
            self.assertIsNone(dictionary_module.valid_in('zh-CN', 'color'))


if __name__ == "__main__":
    unittest.main()
