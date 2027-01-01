# Written by rpte-stubs. Put changes into stubs.toml, not here. 011281800d9502f6
from collections.abc import Mapping
from types import SimpleNamespace
from typing import Any

from flask_principal import Identity
from invenio_communities.communities.records.api import Community
from invenio_communities.permissions import CommunityPermissionPolicy
from invenio_records_resources.services.base.links import (
    ConditionalLink,
    EndpointLink as EndpointLink,
    ExternalLink,
    LinksTemplate as LinksTemplate,
    _LinkKeys,
)

type _Link = ExternalLink | EndpointLink | ConditionalLink | Any
type _LinkContext = _LinkKeys | dict[str, Any]
type _Links = Mapping[str, _Link]

class CommunityLinksTemplate(LinksTemplate):
    _action_link: CommunityEndpointLink
    _available_actions: list[dict[str, str]]

    def __init__(
        self,
        links: _Links,
        action_link: CommunityEndpointLink,
        available_actions: list[dict[str, str]],
        context: _LinkContext | None = None,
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
