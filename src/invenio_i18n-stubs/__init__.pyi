# Written by rpte-stubs. Put changes into stubs.toml, not here. e7d969d0eca112ea
from collections.abc import Callable

from flask_babel import Babel, LazyString, force_locale, get_locale, gettext, lazy_gettext

from .ext import InvenioI18N

__version__: str
_: Callable[..., str]

__all__ = (
    "__version__",
    "force_locale",
    "InvenioI18N",
    "lazy_gettext",
    "gettext",
    "Babel",
    "_",
    "get_locale",
    "LazyString",
)
