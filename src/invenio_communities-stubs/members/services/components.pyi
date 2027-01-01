# Written by rpte-stubs. Put changes into stubs.toml, not here. 9677fe4d979cb969
from typing import Any

from flask_principal import Identity
from invenio_communities.communities.records.api import Community
from invenio_communities.members.records.api import Member
from invenio_communities.members.services.service import MemberService
from invenio_records_resources.services.records.components import ServiceComponent

type _JSON = dict[str, Any]

class CommunityMemberCachingComponent(ServiceComponent):
    service: MemberService  # type: ignore

    def _member_changed(self, member: dict[str, str] | Member, community: Community | None = None) -> None: ...
    def accept_member_request(
        self, identity: Identity, record: Member | None = None, data: _JSON | None = None, **kwargs: Any
    ) -> None: ...
    def members_add(
        self,
        identity: Identity,
        record: dict[str, str] | None = None,
        community: Community | None = None,
        data: _JSON | None = None,
        **kwargs: Any,
    ) -> None: ...
    def members_delete(
        self,
        identity: Identity,
        record: Member | None = None,
        community: Community | None = None,
        data: _JSON | None = None,
        **kwargs: Any,
    ) -> None: ...
    def members_update(
        self,
        identity: Identity,
        record: Member | None = None,
        community: Community | None = None,
        data: _JSON | None = None,
        **kwargs: Any,
    ) -> None: ...
