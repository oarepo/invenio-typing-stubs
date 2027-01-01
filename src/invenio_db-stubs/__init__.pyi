# Written by rpte-stubs. Put changes into stubs.toml, not here. a9e56c4c95efac12
from .ext import InvenioDB
from .shared import db

__version__: str

__all__ = ("__version__", "db", "InvenioDB")
