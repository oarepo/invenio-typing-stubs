# Written by rpte-stubs. Put changes into stubs.toml, not here. 32913c0c96123624
from typing import Any

from flask.app import Flask
from flask.blueprints import Blueprint as _Blueprint
from flask.wrappers import Response
from flask_security.views import anonymous_user_required

from ..captcha import challenge_view as challenge_view, is_altcha_enabled as is_altcha_enabled
from .security import revoke_session as revoke_session, security as security

@anonymous_user_required
def login(*args: Any, **kwargs: Any) -> Response | str: ...
def create_settings_blueprint(app: Flask) -> _Blueprint: ...
