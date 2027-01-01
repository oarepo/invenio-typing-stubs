# Written by rpte-stubs. Put changes into stubs.toml, not here. 93db7dbbbfdfd144
from collections.abc import Callable
from typing import Any

from flask.blueprints import Blueprint as _Blueprint
from flask.wrappers import Response
from flask_login import login_required

from ..provider import oauth2

blueprint: _Blueprint

def error_handler(f: Callable[..., str | Response]) -> Callable[..., str | Response]: ...
@blueprint.route("/authorize", methods=["GET", "POST"])
@login_required
@oauth2.authorize_handler
def authorize(*args: Any, **kwargs: Any) -> bool | str: ...
@blueprint.route("/token", methods=["POST"])
@oauth2.token_handler
def access_token() -> None: ...
@blueprint.route("/errors")
def errors() -> str: ...
@blueprint.route("/ping", methods=["GET", "POST"])
@oauth2.require_oauth()
def ping() -> Response: ...
@blueprint.route("/info")
@oauth2.require_oauth("test:scope")
def info() -> Response: ...
@blueprint.route("/invalid")
@oauth2.require_oauth("invalid_scope")
def invalid() -> Response: ...
