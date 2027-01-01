# Written by rpte-stubs. Put changes into stubs.toml, not here. ce9059adbcde1c9c
from types import SimpleNamespace

from flask_principal import Identity
from invenio_communities.communities.records.api import Community
from invenio_communities.permissions import CommunityPermissionPolicy
from invenio_records_resources.services.base.links import EndpointLink, LinksTemplate

class CommunityLinksTemplate(LinksTemplate):
    _action_link: CommunityEndpointLink
    _available_actions: list[dict[str, str]]

    def __init__(
        self,
        links: dict[str, CommunityEndpointLink | CommunityUIEndpointLink],
        action_link: CommunityEndpointLink,
        available_actions: list[dict[str, str]],
        context: dict[str, type[CommunityPermissionPolicy]] | None = None,
    ) -> None: ...
    def expand(self, identity: Identity, community: Community | SimpleNamespace) -> dict[str, str]: ...

class CommunityEndpointLink(EndpointLink):
    @staticmethod
    def vars(
        record: Community | SimpleNamespace, vars: dict[str, Identity | str | type[CommunityPermissionPolicy]]
    ) -> None: ...

class CommunityUIEndpointLink(EndpointLink):
    @staticmethod
    def vars(
        record: Community | SimpleNamespace, vars: dict[str, Identity | str | type[CommunityPermissionPolicy]]
    ) -> None: ...
