# Written by rpte-stubs. Put changes into stubs.toml, not here. 1a72fb2b597780c3
from functools import partial

from flask.wrappers import Response
from invenio_files_rest.helpers import sanitize_mimetype as sanitize_mimetype

def redirect_stream(
    s3_url_builder: partial[str],
    filename: str,
    mimetype: str | None = None,
    restricted: bool = True,
    as_attachment: bool = False,
    trusted: bool = False,
) -> Response: ...
