# Written by rpte-stubs. Put changes into stubs.toml, not here. d4e62139819e0adb
from collections.abc import Generator
from json.encoder import JSONEncoder
from zoneinfo import ZoneInfo

from _typeshed import Incomplete
from babel.core import Locale as _Locale
from flask.app import Flask
from flask_babel import Babel

current_i18n: InvenioI18N

text_type = str

def get_lazystring_encoder(app: Flask) -> type[JSONEncoder]: ...

class InvenioI18N(object):
    babel: Babel
    entry_point_group: str
    translation_bundle_entry_point: str
    _locales_cache: list[_Locale] | None
    _languages_cache: list[tuple[str, str]] | None

    def __init__(
        self,
        app: Flask | None = None,
        date_formats: Incomplete | None = None,
        localeselector: Incomplete | None = None,
        timezoneselector: Incomplete | None = None,
        entry_point_group: str = "invenio_i18n.translations",
        translation_bundle_entry_point: str = "invenio_i18n.translations_bundle",
    ) -> None: ...
    def init_app(
        self, app: Flask, localeselector: Incomplete | None = None, timezoneselector: Incomplete | None = None
    ) -> None: ...
    def init_config(self, app: Flask) -> None: ...
    def get_translation_directories(self, app: Flask) -> list[str]: ...
    def iter_languages(self) -> Generator[tuple[str, str], None, None]: ...
    def get_languages(self) -> list[tuple[str, str]]: ...
    def get_locales(self) -> list[_Locale]: ...
    def is_locale_available(self, locale: str | None) -> bool: ...
    @property
    def locale(self) -> _Locale: ...
    @property
    def language(self) -> str: ...
    @property
    def timezone(self) -> ZoneInfo: ...
