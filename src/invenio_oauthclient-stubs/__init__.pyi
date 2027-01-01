# Written by rpte-stubs. Put changes into stubs.toml, not here. 3a1cd11057fa1512
from .ext import InvenioOAuthClient, InvenioOAuthClientREST
from .oauth import oauth_link_external_id, oauth_unlink_external_id
from .proxies import current_oauthclient

__version__: str

__all__ = (
    "__version__",
    "current_oauthclient",
    "InvenioOAuthClient",
    "InvenioOAuthClientREST",
    "oauth_link_external_id",
    "oauth_unlink_external_id",
)
