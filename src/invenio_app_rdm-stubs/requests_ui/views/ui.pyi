# Written by rpte-stubs. Put changes into stubs.toml, not here. be58bd00b64e8042
from flask.app import Flask
from flask.blueprints import Blueprint as _Blueprint
from invenio_pidstore.errors import PIDDeletedError as PIDDeletedError, PIDDoesNotExistError as PIDDoesNotExistError
from invenio_rdm_records.access_requests_ui.views import (
    read_request as read_request,
    verify_access_request_token as verify_access_request_token,
)
from invenio_records_resources.services.errors import PermissionDeniedError as PermissionDeniedError
from invenio_requests.views.ui import (
    not_found_error as not_found_error,
    record_permission_denied_error as record_permission_denied_error,
    record_tombstone_error as record_tombstone_error,
)

from ...records_ui.searchapp import search_app_context as search_app_context
from .requests import (
    community_dashboard_invitation_view as community_dashboard_invitation_view,
    community_dashboard_membership_request_view as community_dashboard_membership_request_view,
    community_dashboard_request_view as community_dashboard_request_view,
    is_accepted_request as is_accepted_request,
    rerun_check_view as rerun_check_view,
    user_dashboard_request_view as user_dashboard_request_view,
)

def create_ui_blueprint(app: Flask) -> _Blueprint: ...
