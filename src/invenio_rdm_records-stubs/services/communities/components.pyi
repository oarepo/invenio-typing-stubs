# Written by rpte-stubs. Put changes into stubs.toml, not here. 5c35f42409b31748
from typing import Any

from flask_principal import Identity
from invenio_communities.communities.records.api import Community
from invenio_communities.communities.services.components import CommunityAccessComponent as BaseAccessComponent
from invenio_communities.communities.services.service import CommunityService
from invenio_records_resources.services.records.components.base import ServiceComponent

type _JSON = dict[str, Any]

class CommunityAccessComponent(BaseAccessComponent):
    service: CommunityService

    def _check_visibility(self, identity: Identity, record: Community) -> None: ...
    def update(
        self, identity: Identity, data: _JSON | None = None, record: Community | None = None, **kwargs: Any
    ) -> None: ...

CommunityServiceComponents: list[type[ServiceComponent]]
