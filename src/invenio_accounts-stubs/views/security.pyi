# Written by rpte-stubs. Put changes into stubs.toml, not here. d0fee9365732af84
from flask.wrappers import Response
from flask_login import login_required
from invenio_db import db as db
from invenio_i18n import gettext as _

from ..forms import RevokeForm as RevokeForm
from ..models import SessionActivity as SessionActivity
from ..sessions import delete_session as delete_session

@login_required
def security() -> str: ...
@login_required
def revoke_session() -> Response: ...
