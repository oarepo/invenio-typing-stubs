# Written by rpte-stubs. Put changes into stubs.toml, not here. 3a9d8f294aa6dcd6
from .decorators import require_api_auth, require_oauth_scopes
from .ext import InvenioOAuth2Server, InvenioOAuth2ServerREST
from .proxies import current_oauth2server

__version__: str

__all__ = (
    "__version__",
    "InvenioOAuth2Server",
    "InvenioOAuth2ServerREST",
    "require_api_auth",
    "require_oauth_scopes",
    "current_oauth2server",
)
