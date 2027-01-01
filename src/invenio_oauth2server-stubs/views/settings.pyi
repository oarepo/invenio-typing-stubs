# Written by rpte-stubs. Put changes into stubs.toml, not here. 8f2bca54121e4429
from collections.abc import Callable

from flask.blueprints import Blueprint as _Blueprint
from flask.wrappers import Response
from flask_login import login_required
from invenio_db import db as db

from ..forms import ClientForm as ClientForm, TokenForm as TokenForm
from ..models import Client as Client, Token as Token
from ..proxies import current_oauth2server as current_oauth2server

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
