# Written by rpte-stubs. Put changes into stubs.toml, not here. c9538eff1e063e31
from collections.abc import Callable
from datetime import datetime
from typing import Any, NoReturn
from uuid import UUID

from flask_principal import Identity
from invenio_communities.communities.records.api import Community
from invenio_communities.members.records.api import Member
from invenio_communities.members.services.config import (
    InvitationsSearchOptions,
    MemberServiceConfig,
    PublicSearchOptions,
)
from invenio_communities.roles import Role
from invenio_db.uow import UnitOfWork
from invenio_indexer.api import RecordIndexer
from invenio_records_resources.services import LinksTemplate
from invenio_records_resources.services.records import RecordService, ServiceSchemaWrapper
from invenio_records_resources.services.records.results import RecordList
from invenio_requests.services.requests.results import RequestItem
from opensearch_dsl.query import Bool, Query, Term, Terms

from ..records.api import ArchivedMemberRequest

type _JSON = dict[str, Any]

def invite_expires_at() -> datetime: ...

class MemberService(RecordService):
    config: MemberServiceConfig  # type: ignore

    @property
    def community_cls(self) -> type[Community]: ...
    @property
    def archive_cls(self) -> type[ArchivedMemberRequest]: ...
    @property
    def member_dump_schema(self) -> ServiceSchemaWrapper: ...
    @property
    def public_dump_schema(self) -> ServiceSchemaWrapper: ...
    @property
    def add_schema(self) -> ServiceSchemaWrapper: ...
    @property
    def invite_schema(self) -> ServiceSchemaWrapper: ...
    @property
    def update_schema(self) -> ServiceSchemaWrapper: ...
    @property
    def delete_schema(self) -> ServiceSchemaWrapper: ...
    @property
    def request_membership_schema(self) -> ServiceSchemaWrapper: ...
    @property
    def archive_indexer(self) -> RecordIndexer: ...
    def add(self, identity: Identity, community_id: str | UUID, data: _JSON, uow: UnitOfWork | None = None) -> bool: ...
    def _create(
        self,
        identity: Identity,
        community_id: str | UUID,
        data: _JSON,
        schema: ServiceSchemaWrapper,
        action: str,
        factory: Callable[..., None],
        uow: UnitOfWork,
    ) -> bool: ...
    def _add_factory(
        self,
        identity: Identity,
        community: Community,
        role: Role,
        visible: bool,
        member: dict[str, str],
        message: str | None,
        uow: UnitOfWork,
        active: bool = True,
        request_id: str | UUID | None = None,
        **kwargs: Any,
    ) -> None: ...
    def _members_search(
        self,
        identity: Identity,
        community_id: str | UUID,
        permission_action: str,
        schema: ServiceSchemaWrapper,
        search_opts: type[InvitationsSearchOptions | PublicSearchOptions],
        extra_filter: Bool | Term | None = None,
        params: _JSON | None = None,
        search_preference: str | None = None,
        links_tpl: LinksTemplate | None = None,
        scan: bool = False,
        scan_params: _JSON | None = None,
        **kwargs: Any,
    ) -> RecordList: ...
    def search(
        self,
        identity: Identity,
        community_id: str | UUID,
        params: _JSON | None = None,
        search_preference: str | None = None,
        extra_filter: Query | None = None,
        **kwargs: Any,
    ) -> RecordList: ...
    def scan(
        self,
        identity: Identity,
        community_id: str | UUID,
        params: _JSON | None = None,
        search_preference: str | None = None,
        extra_filter: Terms | None = None,
        **kwargs: Any,
    ) -> RecordList: ...
    def search_public(
        self,
        identity: Identity,
        community_id: str | UUID,
        params: _JSON | None = None,
        search_preference: str | None = None,
        **kwargs: Any,
    ) -> RecordList: ...
    def read_memberships(self, identity: Identity) -> dict[str, list[tuple[str, str]]]: ...
    def update(
        self,
        identity: Identity,
        community_id: str | UUID,
        data: _JSON,
        uow: UnitOfWork | None = None,
        refresh: bool = False,
    ) -> bool: ...
    def _update(
        self,
        identity: Identity,
        community: Community,
        member: Member,
        role: Role | None,
        visible: bool | None,
        group_notification_enabled: bool | None,
        uow: UnitOfWork,
    ) -> bool: ...
    def delete(
        self, identity: Identity, community_id: str | UUID, data: _JSON, uow: UnitOfWork | None = None
    ) -> bool: ...
    def read_many(self, *args: Any, **kwargs: Any) -> NoReturn: ...
    def read_all(self, *args: Any, **kwargs: Any) -> NoReturn: ...
    def read(self, *args: Any, **kwargs: Any) -> NoReturn: ...
    def create(self, *args: Any, **kwargs: Any) -> NoReturn: ...
    def rebuild_index(self, identity: Identity, uow: UnitOfWork | None = None) -> bool: ...
    def accept_member_request(
        self, identity: Identity, request_id: str | UUID, uow: UnitOfWork | None = None
    ) -> None: ...
    def close_member_request(
        self, identity: Identity, request_id: str | UUID, uow: UnitOfWork | None = None
    ) -> None: ...
    def _invite_factory(
        self,
        identity: Identity,
        community: Community,
        role: Role,
        visible: bool,
        member: dict[str, str],
        message: str | None,
        uow: UnitOfWork,
        **kwargs: Any,
    ) -> None: ...
    def invite(
        self, identity: Identity, community_id: str | UUID, data: _JSON, uow: UnitOfWork | None = None
    ) -> bool: ...
    @property
    def invitation_dump_schema(self) -> ServiceSchemaWrapper: ...
    def search_invitations(
        self,
        identity: Identity,
        community_id: str | UUID,
        params: _JSON | None = None,
        search_preference: str | None = None,
        **kwargs: Any,
    ) -> RecordList: ...
    def request_membership(
        self, identity: Identity, community_id: str | UUID, data: _JSON, uow: UnitOfWork | None = None
    ) -> RequestItem: ...
    def search_membership_requests(
        self,
        identity: Identity,
        community_id: str | UUID,
        params: _JSON | None = None,
        search_preference: str | None = None,
        **kwargs: Any,
    ) -> RecordList: ...
    def get_request_id_of_pending_member(self, identity: Identity, community_id: str | UUID) -> UUID | None: ...
