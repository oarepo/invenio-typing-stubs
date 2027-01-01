# Written by rpte-stubs. Put changes into stubs.toml, not here. d452766033d58b2b
from invenio_i18n import _ as _
from invenio_rest.errors import RESTException as RESTException

class ResourceAccessTokenError(RESTException):
    code: int

class MissingTokenIDError(ResourceAccessTokenError):
    description: str

class InvalidTokenIDError(ResourceAccessTokenError):
    description: str

class TokenDecodeError(ResourceAccessTokenError):
    description: str

class InvalidTokenError(ResourceAccessTokenError):
    description: str

class InvalidTokenSubjectError(ResourceAccessTokenError):
    description: str

class ExpiredTokenError(InvalidTokenError):
    description: str

class RATFeatureDisabledError(ResourceAccessTokenError):
    description: str
