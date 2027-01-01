# Written by rpte-stubs. Put changes into stubs.toml, not here. cac16193ad321049
from typing import Any

from flask.wrappers import Response
from invenio_access.permissions import system_identity as system_identity
from invenio_i18n import lazy_gettext as _
from invenio_mail.tasks import send_email as send_email
from invenio_requests.proxies import current_requests_service as current_requests_service
from invenio_requests.services.requests.results import RequestItem
from invenio_requests.views.decorators import pass_request as pass_request

from ..proxies import current_rdm_records_service as current_service
from ..requests.access.requests import GuestAcceptAction as GuestAcceptAction
from ..services.errors import AccessRequestExistsError as AccessRequestExistsError

def verify_access_request_token() -> Response: ...
def read_request(request: RequestItem, **kwargs: Any) -> str: ...
