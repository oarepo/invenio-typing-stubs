# Written by rpte-stubs. Put changes into stubs.toml, not here. 114a3ab7c59b0941
from flask_principal import Identity
from invenio_rdm_records.services.permissions import RDMRequestsPermissionPolicy
from invenio_records_resources.services import RecordEndpointLink
from invenio_records_resources.services.base.links import Link
from invenio_requests.records.api import Request

class RequestRecordLink(Link):
    @staticmethod
    def vars(request: Request, vars: dict[str, Identity | str]) -> None: ...

class RecordEndpointLinkFromRequest(RecordEndpointLink):
    @staticmethod
    def vars(request: Request, vars: dict[str, Identity | str | type[RDMRequestsPermissionPolicy]]) -> None: ...
