# Written by rpte-stubs. Put changes into stubs.toml, not here. b0e09176acfa4090
from typing import Any

from flask_principal import Identity as Identity
from invenio_accounts.models import Role as Role
from invenio_communities.communities.records.api import Community
from invenio_communities.members.records.api import Member, MemberMixin as MemberMixin
from invenio_communities.members.services.service import MemberService
from invenio_i18n import lazy_gettext as _
from invenio_records_resources.services.records.components import ServiceComponent as ServiceComponent

from ...proxies import current_identities_cache as current_identities_cache
from ...utils import (
    on_group_membership_change as on_group_membership_change,
    on_user_membership_change as on_user_membership_change,
)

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
