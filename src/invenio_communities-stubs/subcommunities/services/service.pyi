# Written by rpte-stubs. Put changes into stubs.toml, not here. 380756efc78d7905
from datetime import datetime
from typing import Any
from uuid import UUID

import invenio_communities.notifications.builders as notifications
from flask_principal import Identity
from invenio_communities.communities.services.service import CommunityService
from invenio_communities.generators import _Need
from invenio_communities.proxies import current_communities as current_communities, current_roles as current_roles
from invenio_communities.subcommunities.services.config import SubCommunityServiceConfig
from invenio_communities.subcommunities.services.request import SubCommunityRequest
from invenio_db.uow import UnitOfWork
from invenio_i18n import gettext as _
from invenio_notifications.services.uow import NotificationOp as NotificationOp
from invenio_records_resources.services.base import LinksTemplate as LinksTemplate, Service as Service
from invenio_records_resources.services.records.results import ExpandableField
from invenio_records_resources.services.records.schema import ServiceSchemaWrapper as ServiceSchemaWrapper
from invenio_records_resources.services.uow import unit_of_work as unit_of_work
from invenio_requests import current_request_type_registry as current_request_type_registry
from invenio_requests.proxies import current_requests_service as requests_service
from invenio_requests.services.requests.results import RequestItem

from .errors import ParentChildrenNotAllowed as ParentChildrenNotAllowed
from .request import SubCommunityInvitationRequest as SubCommunityInvitationRequest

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
