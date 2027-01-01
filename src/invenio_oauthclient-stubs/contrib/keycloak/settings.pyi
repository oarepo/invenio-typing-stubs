# Written by rpte-stubs. Put changes into stubs.toml, not here. 4b98823aa6fed085
from typing import Any

from flask_babel.speaklater import LazyString
from invenio_oauthclient.contrib.settings import OAuthSettingsHelper as OAuthSettingsHelper

class KeycloakSettingsHelper(OAuthSettingsHelper):
    _realm_url: str
    _user_info_url: str
    _handlers: dict[str, Any]
    _rest_handlers: dict[str, Any]

    def __init__(
        self,
        title: LazyString | str,
        description: LazyString | str,
        base_url: str,
        realm: str,
        app_key: str | None = None,
        icon: str | None = None,
        scopes: str = "openid",
        legacy_url_path: bool = True,
        **kwargs: Any,
    ) -> None: ...
    @property
    def user_info_url(self) -> str: ...
    @property
    def realm_url(self) -> str: ...
    @staticmethod
    def make_url(realm_url: str, endpoint: str) -> str: ...
    def get_handlers(self) -> dict[str, Any]: ...
    def get_rest_handlers(self) -> dict[str, Any]: ...
