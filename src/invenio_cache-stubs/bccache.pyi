# Written by rpte-stubs. Put changes into stubs.toml, not here. 24dd15cf373d43d6
from flask.app import Flask
from jinja2.bccache import MemcachedBytecodeCache

from .proxies import current_cache as current_cache

class BytecodeCache(MemcachedBytecodeCache):
    def __init__(self, app: Flask) -> None: ...
