# Written by rpte-stubs. Put changes into stubs.toml, not here. 74351ceb89315903
from typing import Any, Never
from uuid import UUID

from flask_principal import Identity
from invenio_communities.communities.records.models import CommunityFeatured
from invenio_communities.communities.services.config import CommunityServiceConfig
from invenio_communities.communities.services.links import CommunityLinksTemplate
from invenio_communities.communities.services.results import CommunityFeaturedList, CommunityItem, CommunityListResult
from invenio_communities.members.services.service import MemberService
from invenio_db.uow import UnitOfWork
from invenio_records_resources.services.files.results import FileItem
from invenio_records_resources.services.files.service import FileService
from invenio_records_resources.services.records import RecordService, ServiceSchemaWrapper
from invenio_requests.services.requests.results import RequestList
from invenio_requests.services.results import EntityResolverExpandableField
from opensearch_dsl.query import Bool, Terms
from werkzeug.wsgi import LimitedStream

type _JSON = dict[str, Any]

class CommunityService(RecordService):
    _files: FileService
    _invitations: RecordService | None
    _members: MemberService
    config: CommunityServiceConfig  # type: ignore

    def __init__(
        self,
        config: CommunityServiceConfig,
        files_service: FileService | None = None,
        invitations_service: RecordService | None = None,
        members_service: MemberService | None = None,
    ) -> None: ...
    @property
    def links_item_tpl(self) -> CommunityLinksTemplate: ...
    @property
    def files(self) -> FileService: ...
    @property
    def invitations(self) -> RecordService | None: ...
    @property
    def members(self) -> MemberService: ...
    @property
    def schema_featured(self) -> ServiceSchemaWrapper: ...
    @property
    def schema_tombstone(self) -> ServiceSchemaWrapper: ...
    @property
    def expandable_fields(self) -> list[EntityResolverExpandableField]: ...
    def search_user_communities(
        self,
        identity: Identity,
        params: _JSON | None = None,
        search_preference: str | None = None,
        extra_filter: Bool | None = None,
        **kwargs: Any,
    ) -> CommunityListResult: ...
    def search_community_requests(
        self,
        identity: Identity,
        community_id: str | UUID,
        params: _JSON | None = None,
        search_preference: str | None = None,
        expand: bool = False,
        **kwargs: Any,
    ) -> RequestList: ...
    def rename(
        self,
        identity: Identity,
        id_: str,
        data: _JSON,
        revision_id: int | None = None,
        raise_errors: bool = True,
        uow: UnitOfWork | None = None,
    ) -> CommunityItem: ...
    def read_logo(self, identity: Identity, id_: str) -> FileItem: ...
    def update_logo(
        self,
        identity: Identity,
        id_: str,
        stream: LimitedStream,
        content_length: int | None = None,
        uow: UnitOfWork | None = None,
    ) -> FileItem: ...
    def delete_logo(self, identity: Identity, id_: str, uow: UnitOfWork | None = None) -> FileItem: ...
    def _get_featured_entry(self, raise_error: bool = True, **kwargs: Any) -> tuple[CommunityFeatured, list[str]]: ...
    def featured_search(
        self, identity: Identity, params: _JSON | None = None, search_preference: str | None = None, **kwargs: Any
    ) -> CommunityListResult: ...
    def featured_list(self, identity: Identity, community_id: str) -> CommunityFeaturedList: ...
    def featured_create(
        self,
        identity: Identity,
        community_id: str,
        data: _JSON,
        raise_errors: bool = True,
        uow: UnitOfWork | None = None,
    ) -> CommunityItem: ...
    def featured_update(
        self,
        identity: Identity,
        community_id: str,
        data: _JSON,
        featured_id: int,
        raise_errors: bool = True,
        uow: UnitOfWork | None = None,
    ) -> CommunityItem: ...
    def featured_delete(
        self,
        identity: Identity,
        community_id: str,
        featured_id: int,
        raise_errors: bool = True,
        uow: UnitOfWork | None = None,
    ) -> None: ...
    def delete_community(
        self,
        identity: Identity,
        id_: str,
        data: _JSON | None = None,
        revision_id: int | None = None,
        expand: bool = False,
        uow: UnitOfWork | None = None,
    ) -> CommunityItem: ...
    def delete(
        self,
        identity: Identity,
        id_: str,
        data: _JSON | None = None,
        expand: bool = False,
        revision_id: int | None = None,
        uow: UnitOfWork | None = None,
    ) -> CommunityItem: ...
    def update_tombstone(
        self, identity: Identity, id_: str, data: _JSON, expand: bool = False, uow: UnitOfWork | None = None
    ) -> CommunityItem: ...
    def restore_community(
        self, identity: Identity, id_: str, expand: bool | dict[str, Any] = False, uow: UnitOfWork | None = None
    ) -> CommunityItem: ...
    def mark_community_for_purge(
        self, identity: Identity, id_: str, expand: bool = False, uow: UnitOfWork | None = None
    ) -> CommunityItem: ...
    def unmark_community_for_purge(
        self, identity: Identity, id_: str, expand: bool = False, uow: UnitOfWork | None = None
    ) -> CommunityItem: ...
    def purge_community(self, identity: Identity, id_: str, uow: UnitOfWork | None = None) -> Never: ...
    def search(
        self,
        identity: Identity,
        params: _JSON | None = None,
        search_preference: str | None = None,
        expand: bool = False,
        extra_filter: Bool | Terms | None = None,
        **kwargs: Any,
    ) -> CommunityListResult: ...
    def read(
        self, identity: Identity, id_: str | UUID, expand: bool = False, include_deleted: bool = False
    ) -> CommunityItem: ...
    def update(
        self,
        identity: Identity,
        id_: str | UUID,
        data: _JSON,
        revision_id: int | None = None,
        uow: UnitOfWork | None = None,
        expand: bool = False,
    ) -> CommunityItem: ...
    def on_relation_update(
        self, identity: Identity, record_type: str, records_info: list[tuple[int, str, int]], notif_time: str
    ) -> bool: ...
    def bulk_update_parent(
        self, identity: Identity, community_ids: list[UUID], parent_id: UUID, uow: UnitOfWork | None = None
    ) -> bool: ...
    def search_subcommunities(
        self, identity: Identity, id_: str, params: _JSON | None = None, **kwargs: Any
    ) -> CommunityListResult: ...

def get_cached_community_slug(community_id: str, community_service_id: str = "communities") -> str: ...
