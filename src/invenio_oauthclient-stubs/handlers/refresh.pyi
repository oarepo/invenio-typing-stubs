# Written by rpte-stubs. Put changes into stubs.toml, not here. cb43d3bf17bdaec5
from datetime import datetime

from ..models import RemoteToken

def refresh_access_token(token: RemoteToken) -> tuple[str, str, datetime]: ...
