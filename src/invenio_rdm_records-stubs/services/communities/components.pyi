# Written by rpte-stubs. Put changes into stubs.toml, not here. f3299981e20f3c37
from typing import Any

from flask_principal import Identity
from invenio_communities.communities.records.api import Community
from invenio_communities.communities.records.systemfields.access import VisibilityEnum as VisibilityEnum
from invenio_communities.communities.services.components import (
    ChildrenComponent as ChildrenComponent,
    CommunityAccessComponent as BaseAccessComponent,
    CommunityDeletionComponent as CommunityDeletionComponent,
    CommunityParentComponent as CommunityParentComponent,
    CommunityThemeComponent as CommunityThemeComponent,
    CustomFieldsComponent as CustomFieldsComponent,
    FeaturedCommunityComponent as FeaturedCommunityComponent,
    OAISetComponent as OAISetComponent,
    OwnershipComponent as OwnershipComponent,
    PIDComponent as PIDComponent,
)
from invenio_communities.communities.services.service import CommunityService
from invenio_i18n import lazy_gettext as _
from invenio_records_resources.services.records.components import (
    MetadataComponent as MetadataComponent,
    RelationsComponent as RelationsComponent,
)
from invenio_records_resources.services.records.components.base import ServiceComponent
from invenio_search.engine import dsl as dsl

from ...proxies import current_community_records_service as current_community_records_service
from ..errors import InvalidCommunityVisibility as InvalidCommunityVisibility
from .moderation import ContentModerationComponent as ContentModerationComponent

type _JSON = dict[str, Any]

class CommunityAccessComponent(BaseAccessComponent):
    service: CommunityService

    def _check_visibility(self, identity: Identity, record: Community) -> None: ...
    def update(
        self, identity: Identity, data: _JSON | None = None, record: Community | None = None, **kwargs: Any
    ) -> None: ...

CommunityServiceComponents: list[type[ServiceComponent]]
