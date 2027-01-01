# Written by rpte-stubs. Put changes into stubs.toml, not here. 2c791106b5b05bad
from collections.abc import Callable
from typing import Any

from flask_babel.speaklater import LazyString
from werkzeug import cached_property

type _JSON = dict[str, Any]

class OAuthSettingsHelper:
    _remote_app: dict[str, Any] | None
    _remote_rest_app: dict[str, Any] | None
    base_url: str
    hide_when: bool | Callable[[], bool]
    base_app: dict[str, Any]

    def __init__(
        self,
        title: LazyString | str,
        description: LazyString | str,
        base_url: str,
        app_key: str,
        icon: str | None = None,
        icon_image: str | None = None,
        access_token_url: str | None = None,
        authorize_url: str | None = None,
        access_token_method: str = "POST",
        request_token_params: dict[str, str] | None = None,
        request_token_url: str | None = None,
        precedence_mask: _JSON | None = None,
        signup_options: _JSON | None = None,
        logout_url: str | None = None,
        hide_when: bool | Callable[[], bool] = False,
        link_only: bool = False,
        **kwargs: Any,
    ) -> None: ...
    def get_handlers(self) -> dict[str, Any]: ...
    @cached_property
    def remote_app(self) -> dict[str, Any]: ...
    def get_rest_handlers(self) -> dict[str, Any]: ...
    @cached_property
    def remote_rest_app(self) -> dict[str, Any]: ...
