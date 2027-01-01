# Written by rpte-stubs. Put changes into stubs.toml, not here. d550b4e1fc883327
from _io import StringIO, TextIOWrapper
from _thread import RLock

from flask.app import Flask
from flask_mail import Message

from . import config as config

def print_email(message: Message, app: Flask) -> None: ...

class InvenioMail:
    stream: TextIOWrapper
    _lock: RLock

    def __init__(self, app: Flask | None = None, stream: StringIO | None = None) -> None: ...
    def init_app(self, app: Flask) -> None: ...
    @staticmethod
    def init_config(app: Flask) -> None: ...
    def init_logger(self, app: Flask) -> None: ...
