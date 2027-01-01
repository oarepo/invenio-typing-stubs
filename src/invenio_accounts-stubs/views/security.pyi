# Written by rpte-stubs. Put changes into stubs.toml, not here. fcd53f14d2c4caa6
from flask.wrappers import Response
from flask_login import login_required

@login_required
def security() -> str: ...
@login_required
def revoke_session() -> Response: ...
