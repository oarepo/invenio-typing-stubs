# Written by rpte-stubs. Put changes into stubs.toml, not here. e7d0e353c5e328db
from collections.abc import Callable

from invenio_requests.proxies import current_requests as current_requests
from werkzeug.wrappers.response import Response

def pass_request(
    expand: bool = False,
) -> Callable[[Callable[..., str | Response | None]], Callable[..., str | Response | None]]: ...
