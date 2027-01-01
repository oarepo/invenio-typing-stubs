# Written by rpte-stubs. Put changes into stubs.toml, not here. bafb2175dc6054c3
from datetime import datetime
from typing import Any
from uuid import UUID

from flask_principal import Identity
from invenio_communities.communities.services.service import CommunityService
from invenio_communities.generators import _Need
from invenio_communities.subcommunities.services.config import SubCommunityServiceConfig
from invenio_communities.subcommunities.services.request import SubCommunityRequest
from invenio_db.uow import UnitOfWork
from invenio_records_resources.services.base import LinksTemplate, Service
from invenio_records_resources.services.records.results import ExpandableField
from invenio_records_resources.services.records.schema import ServiceSchemaWrapper
from invenio_requests.services.requests.results import RequestItem

type _JSON = dict[str, Any]

community_service: CommunityService

class SubCommunityService(Service):
    config: SubCommunityServiceConfig  # type: ignore

    @property
    def request_cls(self) -> type[SubCommunityRequest]: ...
    @property
    def schema(self) -> ServiceSchemaWrapper: ...
    @property
    def links_item_tpl(self) -> LinksTemplate: ...
    @property
    def expandable_fields(self) -> list[ExpandableField]: ...
    def _is_owner_of(self, identity: Identity, community: str) -> _Need | None: ...
    def join(self, identity: Identity, id_: UUID, data: _JSON, uow: UnitOfWork | None = None) -> RequestItem: ...
    def create_subcommunity_invitation_request(
        self,
        identity: Identity,
        parent_community_id: str | UUID,
        child_community_id: str | UUID,
        data: _JSON,
        expires_at: datetime | None = None,
        uow: UnitOfWork | None = None,
    ) -> None: ...
