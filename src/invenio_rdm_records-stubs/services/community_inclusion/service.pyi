# Written by rpte-stubs. Put changes into stubs.toml, not here. fe836b51ce632a60
from typing import Any

from flask_principal import Identity
from invenio_communities.communities.records.api import Community
from invenio_db.uow import UnitOfWork
from invenio_rdm_records.records.api import RDMDraft, RDMRecord
from invenio_requests.records.api import Request
from invenio_requests.records.systemfields.relatedrecord import AttrProxy
from invenio_requests.services.requests.results import RequestItem

type _JSON = dict[str, Any]

class CommunityInclusionService:
    @property
    def supported_types(self) -> set[str]: ...
    def submit(
        self,
        identity: Identity,
        record: RDMDraft | RDMRecord,
        community: Community,
        request: Request | AttrProxy,
        data: _JSON,
        uow: UnitOfWork,
    ) -> RequestItem: ...
    def include(self, identity: Identity, community: Community, request: Request, uow: UnitOfWork) -> RequestItem: ...
