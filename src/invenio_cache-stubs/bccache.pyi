# Written by rpte-stubs. Put changes into stubs.toml, not here. f3196b3948825aaa
from flask.app import Flask
from jinja2.bccache import MemcachedBytecodeCache

class BytecodeCache(MemcachedBytecodeCache):
    def __init__(self, app: Flask) -> None: ...
