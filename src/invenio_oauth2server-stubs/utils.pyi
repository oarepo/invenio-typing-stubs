# Written by rpte-stubs. Put changes into stubs.toml, not here. 0cc57eab4b083eb0
from invenio_accounts.errors import JWTDecodeError as _JWTDecodeError, JWTExpiredToken as _JWTExpiredToken
from invenio_accounts.utils import jwt_decode_token as jwt_decode_token
from invenio_db.utils import rebuild_encrypted_properties as rebuild_encrypted_properties
from werkzeug.datastructures.headers import EnvironHeaders

from .errors import (
    JWTDecodeError as JWTDecodeError,
    JWTExpiredToken as JWTExpiredToken,
    JWTInvalidHeaderError as JWTInvalidHeaderError,
    JWTInvalidIssuer as JWTInvalidIssuer,
)
from .models import Token as Token

def rebuild_access_tokens(old_key: str) -> None: ...
def jwt_verify_token(headers: EnvironHeaders) -> dict[str, int | str]: ...
