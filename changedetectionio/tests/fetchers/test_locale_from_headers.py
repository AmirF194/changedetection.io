"""
Unit tests for changedetectionio/content_fetchers/base.py::locale_from_headers

Pure function - no browser or live server needed.
"""

from changedetectionio.content_fetchers.base import locale_from_headers


class TestLocaleFromHeaders:
    def test_single_tag(self):
        assert locale_from_headers({'Accept-Language': 'ja'}) == 'ja'

    def test_first_tag_with_quality_values(self):
        # e.g. "ja,en;q=0.9" -> the first, highest-priority tag
        assert locale_from_headers({'Accept-Language': 'ja,en;q=0.9'}) == 'ja'

    def test_quality_value_on_first_tag_is_stripped(self):
        assert locale_from_headers({'Accept-Language': 'de-DE;q=0.8,en;q=0.5'}) == 'de-DE'

    def test_surrounding_whitespace_is_stripped(self):
        assert locale_from_headers({'Accept-Language': ' fr-FR , en;q=0.9'}) == 'fr-FR'

    def test_no_accept_language_header_returns_none(self):
        assert locale_from_headers({'User-Agent': 'test'}) is None

    def test_empty_headers_returns_none(self):
        assert locale_from_headers({}) is None

    def test_none_headers_returns_none(self):
        assert locale_from_headers(None) is None

    def test_empty_accept_language_value_returns_none(self):
        assert locale_from_headers({'Accept-Language': ''}) is None
