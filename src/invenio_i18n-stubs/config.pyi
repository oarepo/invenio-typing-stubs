# Written by rpte-stubs. Put changes into stubs.toml, not here. 57c093b522e8de6a
from flask_babel.speaklater import LazyString

I18N_TRANSLATIONS_PATHS: list[str]
I18N_LANGUAGES: list[tuple[str, str | LazyString]]
I18N_SET_LANGUAGE_URL: str
I18N_DEFAULT_REDIRECT_ENDPOINT: str | None
I18N_SESSION_KEY: str
I18N_USER_LANG_ATTR: str
I18N_JS_DISTR_EXCEPTIONAL_PACKAGE_MAP: dict[str, str]
I18N_TRANSIFEX_JS_RESOURCES_MAP: dict[str, str]
