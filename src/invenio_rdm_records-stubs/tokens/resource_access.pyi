# Written by rpte-stubs. Put changes into stubs.toml, not here. 2449796b86d52660
from invenio_db import db as db
from invenio_oauth2server.models import Token as Token
from marshmallow import Schema
from marshmallow.fields import String

from .errors import (
    ExpiredTokenError as ExpiredTokenError,
    InvalidTokenError as InvalidTokenError,
    InvalidTokenIDError as InvalidTokenIDError,
    MissingTokenIDError as MissingTokenIDError,
    TokenDecodeError as TokenDecodeError,
)
from .scopes import tokens_generate_scope as tokens_generate_scope

class SubjectSchema(Schema):
    pid_value: String
    file_key: String
    permission: String

def validate_rat(token: str) -> tuple[int, dict[str, str]]: ...
