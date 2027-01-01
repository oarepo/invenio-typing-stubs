# Written by rpte-stubs. Put changes into stubs.toml, not here. e9d27d2499c01616
from flask_principal import Identity
from invenio_rdm_records.services.permissions import RDMRequestsPermissionPolicy
from invenio_records_resources.services import RecordEndpointLink as RecordEndpointLink
from invenio_records_resources.services.base.links import Link as Link
from invenio_requests.records.api import Request

class RequestRecordLink(Link):
    @staticmethod
    def vars(request: Request, vars: dict[str, Identity | str]) -> None: ...

class RecordEndpointLinkFromRequest(RecordEndpointLink):
    @staticmethod
    def vars(request: Request, vars: dict[str, Identity | str | type[RDMRequestsPermissionPolicy]]) -> None: ...
