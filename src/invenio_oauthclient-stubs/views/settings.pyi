# Written by rpte-stubs. Put changes into stubs.toml, not here. 65aa08dde49d098a
from flask.blueprints import Blueprint as _Blueprint
from flask_login import login_required

blueprint: _Blueprint

@blueprint.route("/", methods=["GET", "POST"])
@login_required
def index() -> str: ...
