# Written by rpte-stubs. Put changes into stubs.toml, not here. d0d81e7d2b0478f7
from werkzeug.wsgi import LimitedStream

class RequestStreamParser:
    def parse(self) -> dict[str, int | LimitedStream]: ...
