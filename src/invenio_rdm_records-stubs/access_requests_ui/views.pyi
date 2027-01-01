# Written by rpte-stubs. Put changes into stubs.toml, not here. 09781646afe2c449
from typing import Any

from flask.wrappers import Response
from invenio_requests.services.requests.results import RequestItem

def verify_access_request_token() -> Response: ...
def read_request(request: RequestItem, **kwargs: Any) -> str: ...
