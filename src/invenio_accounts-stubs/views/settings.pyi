# Written by rpte-stubs. Put changes into stubs.toml, not here. e1f46a50c69c6bfc
from typing import Any

from flask.app import Flask
from flask.blueprints import Blueprint as _Blueprint
from flask.wrappers import Response
from flask_security.views import anonymous_user_required

@anonymous_user_required
def login(*args: Any, **kwargs: Any) -> Response | str: ...
def create_settings_blueprint(app: Flask) -> _Blueprint: ...
