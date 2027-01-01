# Written by rpte-stubs. Put changes into stubs.toml, not here. 163b7bec3255a0e9
from collections.abc import Callable

from flask.app import Flask
from flask_caching import Cache

from . import config as config
from ._compat import string_types as string_types

class InvenioCache(object):
    cache: Cache
    is_authenticated_callback: Callable[[], bool]

    def __init__(self, app: Flask | None = None) -> None: ...
    def init_app(self, app: Flask) -> None: ...
    def init_config(self, app: Flask) -> None: ...

def _callback_factory(callback_imp: Callable[[], bool] | str | None) -> Callable[[], bool]: ...
