# Written by rpte-stubs. Put changes into stubs.toml, not here. 1ed91e36363d9fb0
from invenio_requests.records.api import RequestEvent

from ..errors import ChildrenNotSupportedError as ChildrenNotSupportedError

def validate_children_allowed(event: RequestEvent) -> None: ...
