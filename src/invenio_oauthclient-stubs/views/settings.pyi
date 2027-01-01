# Written by rpte-stubs. Put changes into stubs.toml, not here. a63059d68b26479f
from flask.blueprints import Blueprint as _Blueprint
from flask_login import login_required

from ..models import RemoteAccount as RemoteAccount
from ..proxies import current_oauthclient as current_oauthclient

blueprint: _Blueprint

@blueprint.route("/", methods=["GET", "POST"])
@login_required
def index() -> str: ...
