# Written by rpte-stubs. Put changes into stubs.toml, not here. 1838c63cdb5e8ccf
from typing import Any

from flask_principal import Identity
from invenio_access.permissions import system_identity as system_identity
from invenio_communities import current_communities as current_communities
from invenio_communities.communities.records.api import Community
from invenio_db.uow import UnitOfWork
from invenio_drafts_resources.records.api import Draft, Record
from invenio_i18n import gettext as _
from invenio_requests import (
    current_events_service as current_events_service,
    current_requests_service as current_requests_service,
)
from invenio_requests.customizations.event_types import CommentEventType as CommentEventType
from invenio_requests.records.api import Request
from invenio_requests.records.systemfields.relatedrecord import AttrProxy
from invenio_requests.services.requests.results import RequestItem

from ...requests.community_inclusion import CommunityInclusion as CommunityInclusion
from ...requests.community_submission import CommunitySubmission as CommunitySubmission

type _JSON = dict[str, Any]

class CommunityInclusionService:
    @property
    def supported_types(self) -> set[str]: ...
    def submit(
        self,
        identity: Identity,
        record: Draft | Record,
        community: Community,
        request: Request | AttrProxy,
        data: _JSON | None,
        uow: UnitOfWork,
    ) -> RequestItem: ...
    def include(self, identity: Identity, community: Community, request: Request, uow: UnitOfWork) -> RequestItem: ...
