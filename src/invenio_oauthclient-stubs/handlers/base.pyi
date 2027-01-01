# Written by rpte-stubs. Put changes into stubs.toml, not here. efc7d228020a022e
from typing import Any

from flask_oauthlib.client import OAuthRemoteApp
from invenio_db import db as db

from ..errors import OAuthClientUnAuthorized as OAuthClientUnAuthorized
from ..models import RemoteAccount as RemoteAccount
from .utils import require_more_than_one_external_account as require_more_than_one_external_account

def base_disconnect_handler(remote: OAuthRemoteApp, *args: Any, **kwargs: Any) -> None: ...
