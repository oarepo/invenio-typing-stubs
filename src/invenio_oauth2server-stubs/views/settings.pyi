# Written by rpte-stubs. Put changes into stubs.toml, not here. e82195086aa15396
from collections.abc import Callable

from flask.blueprints import Blueprint as _Blueprint
from flask.wrappers import Response
from flask_login import login_required

from ..models import Client, Token

blueprint: _Blueprint

def client_getter() -> Callable[[Callable[[Client], Response | str]], Callable[..., Response | str]]: ...
def token_getter(
    is_personal: bool = True, is_internal: bool = False
) -> Callable[[Callable[[Token], Response | str]], Callable[..., Response | str]]: ...
@blueprint.route("/", methods=["GET", "POST"])
@login_required
def index() -> str: ...
@blueprint.route("/clients/new/", methods=["GET", "POST"])
@login_required
def client_new() -> Response | str: ...
@blueprint.route("/clients/<string:client_id>/", methods=["GET", "POST"])
@login_required
def client_view(client: Client) -> Response | str: ...
@blueprint.route("/clients/<string:client_id>/reset/", methods=["POST"])
@login_required
def client_reset(client: Client) -> Response: ...
@blueprint.route("/tokens/new/", methods=["GET", "POST"])
@login_required
def token_new() -> Response | str: ...
@blueprint.route("/tokens/<string:token_id>/", methods=["GET", "POST"])
@login_required
def token_view(token: Token) -> Response | str: ...
@blueprint.route("/tokens/<string:token_id>/revoke/", methods=["GET"])
@login_required
def token_revoke(token: Token) -> Response: ...
@blueprint.route("/tokens/<string:token_id>/view/", methods=["GET"])
@login_required
def token_permission_view(token: Token) -> str: ...
