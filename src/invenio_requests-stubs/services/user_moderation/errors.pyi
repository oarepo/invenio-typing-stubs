# Written by rpte-stubs. Put changes into stubs.toml, not here. a6f5e35969523871
from flask_babel.speaklater import LazyString

class InvalidCreator(Exception):
    description: LazyString

class OpenRequestAlreadyExists(Exception):
    description: LazyString
