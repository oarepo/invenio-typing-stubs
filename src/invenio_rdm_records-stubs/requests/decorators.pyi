# Written by rpte-stubs. Put changes into stubs.toml, not here. 7dbf6efc2642b315
from collections.abc import Callable
from typing import Any

from invenio_requests.services.requests.results import RequestItem

def request_next_link(**kwargs: Any) -> Callable[[Callable[..., RequestItem]], Callable[..., RequestItem]]: ...
