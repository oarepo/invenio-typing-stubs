# Written by rpte-stubs. Put changes into stubs.toml, not here. 3091db4914908d60
from functools import partial

from _typeshed import Incomplete
from flask.wrappers import Response

def redirect_stream(
    s3_url_builder: partial[Incomplete],
    filename: str,
    mimetype: str | None = None,
    restricted: bool = True,
    as_attachment: bool = False,
    trusted: bool = False,
) -> Response: ...
