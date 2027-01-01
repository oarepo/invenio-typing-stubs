# Written by rpte-stubs. Put changes into stubs.toml, not here. 15541060874c6ff4
from typing import Any

from flask_principal import Identity
from invenio_communities.generators import _Need
from invenio_records_resources.references.entity_resolvers import RecordPKProxy, RecordResolver
from invenio_records_resources.references.entity_resolvers.base import _NeedsKeys

from .records.api import Community

type _NeedsContext = _NeedsKeys | dict[str, Any]

def pick_fields(identity: Identity, community_dict: dict[str, Any]) -> dict[str, Any]: ...

class CommunityPKProxy(RecordPKProxy):
    def ghost_record(self, value: dict[str, str]) -> dict[str, Any]: ...
    def get_needs(self, ctx: _NeedsContext | None = None) -> list[_Need]: ...
    def pick_resolved_fields(self, identity: Identity, resolved_dict: dict[str, Any]) -> dict[str, Any]: ...

class CommunityResolver(RecordResolver):
    type_id: str

    def __init__(self) -> None: ...
    def _reference_entity(self, entity: Community) -> dict[str, str]: ...
