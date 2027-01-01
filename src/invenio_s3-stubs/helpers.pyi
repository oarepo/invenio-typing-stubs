# Written by rpte-stubs. Put changes into stubs.toml, not here. 59d79fe1f3f085aa
from functools import partial

from _typeshed import Incomplete
from flask.wrappers import Response
from invenio_files_rest.helpers import sanitize_mimetype as sanitize_mimetype

def redirect_stream(
    s3_url_builder: partial[Incomplete],
    filename: str,
    mimetype: str | None = None,
    restricted: bool = True,
    as_attachment: bool = False,
    trusted: bool = False,
) -> Response: ...
