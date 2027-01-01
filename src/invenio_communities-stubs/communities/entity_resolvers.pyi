# Written by rpte-stubs. Put changes into stubs.toml, not here. 3a68b82d00f7cb72
from collections.abc import Collection
from typing import Any

from flask_principal import Identity
from invenio_records_resources.references.entity_resolvers import (
    RecordPKProxy as RecordPKProxy,
    RecordResolver as RecordResolver,
)
from invenio_records_resources.references.entity_resolvers.base import _NeedsKeys

from ..generators import CommunityRoleNeed as CommunityRoleNeed
from ..proxies import current_communities as current_communities, current_roles as current_roles
from .records.api import Community as Community
from .schema import CommunityGhostSchema as CommunityGhostSchema
from .services.config import CommunityServiceConfig as CommunityServiceConfig

type _NeedsContext = _NeedsKeys | dict[str, Any]

def pick_fields(identity: Identity, community_dict: dict[str, Any]) -> dict[str, Any]: ...

class CommunityPKProxy(RecordPKProxy):
    def ghost_record(self, value: dict[str, str]) -> dict[str, Any]: ...
    def get_needs(self, ctx: _NeedsContext | None = None) -> Collection[Any]: ...
    def pick_resolved_fields(self, identity: Identity, resolved_dict: dict[str, Any]) -> dict[str, Any]: ...

class CommunityResolver(RecordResolver):
    type_id: str

    def __init__(self) -> None: ...
    def _reference_entity(self, entity: Any) -> dict[str, str]: ...
