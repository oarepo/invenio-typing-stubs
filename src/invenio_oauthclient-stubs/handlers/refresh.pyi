# Written by rpte-stubs. Put changes into stubs.toml, not here. fd67f7162c3bb334
from datetime import datetime

from invenio_oauthclient.handlers.token import make_expiration_time as make_expiration_time

from ..models import RemoteToken as RemoteToken
from ..proxies import current_oauthclient as current_oauthclient

def refresh_access_token(token: RemoteToken) -> tuple[str, str, datetime]: ...
