# Written by rpte-stubs. Put changes into stubs.toml, not here. 25454ba455e718d4
from collections.abc import Callable, Iterator, MutableMapping
from datetime import tzinfo
from json.encoder import JSONEncoder
from zoneinfo import ZoneInfo

from babel.core import Locale as _Locale
from flask.app import Flask
from flask_babel import Babel

from . import config as config
from .jinja2 import (
    filter_language_name as filter_language_name,
    filter_language_name_local as filter_language_name_local,
    filter_to_user_timezone as filter_to_user_timezone,
    filter_to_utc as filter_to_utc,
)
from .selectors import get_locale as get_locale, get_timezone as get_timezone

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
        date_formats: MutableMapping[str, str | None] | None = None,
        localeselector: Callable[[], str | _Locale | None] | None = None,
        timezoneselector: Callable[[], str | tzinfo | None] | None = None,
        entry_point_group: str = "invenio_i18n.translations",
        translation_bundle_entry_point: str = "invenio_i18n.translations_bundle",
    ) -> None: ...
    def init_app(
        self,
        app: Flask,
        localeselector: Callable[[], str | _Locale | None] | None = None,
        timezoneselector: Callable[[], str | tzinfo | None] | None = None,
    ) -> None: ...
    def init_config(self, app: Flask) -> None: ...
    def get_translation_directories(self, app: Flask) -> list[str]: ...
    def iter_languages(self) -> Iterator[tuple[str, str]]: ...
    def get_languages(self) -> list[tuple[str, str]]: ...
    def get_locales(self) -> list[_Locale]: ...
    def is_locale_available(self, locale: str | None) -> bool: ...
    @property
    def locale(self) -> _Locale: ...
    @property
    def language(self) -> str: ...
    @property
    def timezone(self) -> ZoneInfo: ...
