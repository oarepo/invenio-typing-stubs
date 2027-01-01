# Written by rpte-stubs. Put changes into stubs.toml, not here. 41dceae84c4e55f1
from collections.abc import Callable, Mapping, Sequence
from functools import partial
from typing import Any

from _typeshed import Incomplete
from flask_principal import Identity
from invenio_communities.communities.records.api import Community as Community
from invenio_drafts_resources.records.api import Draft, Record
from invenio_drafts_resources.services.records.components import DraftMediaFilesComponent as DraftMediaFilesComponent
from invenio_drafts_resources.services.records.config import (
    RecordServiceConfig as RecordServiceConfig,
    SearchDraftsOptions as SearchDraftsOptions,
    SearchOptions as SearchOptions,
    SearchVersionsOptions as SearchVersionsOptions,
    is_draft as is_draft,
    is_record as is_record,
)
from invenio_drafts_resources.services.records.search_params import AllVersionsParam as AllVersionsParam
from invenio_indexer.api import RecordIndexer as RecordIndexer
from invenio_rdm_records.records.processors.base import RecordFilesProcessor
from invenio_rdm_records.records.processors.tiles import TilesProcessor as TilesProcessor
from invenio_rdm_records.services.request_policies import PolicyEvaluator
from invenio_rdm_records.services.review.policy import NewRecordVersionReviewPolicy as NewRecordVersionReviewPolicy
from invenio_rdm_records.services.services import RDMRecordService
from invenio_records.dumpers.base import Dumper
from invenio_records_permissions.policies.base import BasePermissionPolicy
from invenio_records_resources.records.api import FileRecord, Record as _Record
from invenio_records_resources.services import (
    ConditionalLink as ConditionalLink,
    EndpointLink as EndpointLink,
    ExternalLink as ExternalLink,
    FileServiceConfig as BaseFileServiceConfig,
    NestedLinks as NestedLinks,
    RecordEndpointLink as RecordEndpointLink,
    pagination_endpoint_links as pagination_endpoint_links,
)
from invenio_records_resources.services.base.components import BaseServiceComponent
from invenio_records_resources.services.base.config import (
    ConfiguratorMixin as ConfiguratorMixin,
    FromConfig as FromConfig,
    FromConfigSearchOptions as FromConfigSearchOptions,
    SearchOptionsMixin as SearchOptionsMixin,
    ServiceConfig as ServiceConfig,
)
from invenio_records_resources.services.base.links import _LinkKeys
from invenio_records_resources.services.files.extractors.zip import ZipExtractor
from invenio_records_resources.services.files.links import FileEndpointLink as FileEndpointLink
from invenio_records_resources.services.files.schema import FileSchema as FileSchema
from invenio_records_resources.services.records.config import (
    RecordServiceConfig as BaseRecordServiceConfig,
    SearchOptions as _SearchOptions,
)
from invenio_records_resources.services.records.facets.facets import Facet
from invenio_records_resources.services.records.params import (
    FacetsParam as FacetsParam,
    PaginationParam as PaginationParam,
    QueryStrParam as QueryStrParam,
)
from invenio_records_resources.services.records.params.base import ParamInterpreter
from invenio_requests.records.systemfields.relatedrecord import AttrProxy
from invenio_requests.services.requests import RequestItem as RequestItem, RequestList as RequestList
from invenio_requests.services.requests.config import RequestSearchOptions as RequestSearchOptions
from marshmallow.schema import Schema
from requests.models import Request as _Request

from ..records import RDMDraft as RDMDraft, RDMRecord as RDMRecord
from ..records.api import RDMDraftMediaFiles as RDMDraftMediaFiles, RDMRecordMediaFiles as RDMRecordMediaFiles
from . import facets as facets
from .components import DefaultRecordsComponents as DefaultRecordsComponents
from .customizations import (
    FromConfigConditionalPIDs as FromConfigConditionalPIDs,
    FromConfigPIDsProviders as FromConfigPIDsProviders,
    FromConfigRequiredPIDs as FromConfigRequiredPIDs,
)
from .permissions import RDMRecordPermissionPolicy as RDMRecordPermissionPolicy
from .request_policies import (
    FileModificationPolicyEvaluator as FileModificationPolicyEvaluator,
    QuotaIncreasePolicyEvaluator as QuotaIncreasePolicyEvaluator,
    RDMRecordDeletionPolicy as RDMRecordDeletionPolicy,
)
from .result_items import (
    GrantItem as GrantItem,
    GrantList as GrantList,
    SecretLinkItem as SecretLinkItem,
    SecretLinkList as SecretLinkList,
)
from .results import RDMRecordList as RDMRecordList, RDMRecordRevisionsList as RDMRecordRevisionsList
from .schemas import RDMParentSchema as RDMParentSchema, RDMRecordSchema as RDMRecordSchema
from .schemas.community_records import CommunityRecordsSchema as CommunityRecordsSchema
from .schemas.parent.access import (
    AccessSettingsSchema as AccessSettingsSchema,
    Grant as GrantSchema,
    Grants as GrantsSchema,
    RequestAccessSchema as RequestAccessSchema,
    SecretLink as SecretLinkSchema,
)
from .schemas.parent.communities import CommunitiesSchema as CommunitiesSchema
from .schemas.quota import QuotaSchema as QuotaSchema, UserQuotaSchema as UserQuotaSchema
from .schemas.record_communities import RecordCommunitiesSchema as RecordCommunitiesSchema
from .schemas.tombstone import TombstoneSchema as TombstoneSchema
from .search_params import (
    MetricsParam as MetricsParam,
    PublishedRecordsParam as PublishedRecordsParam,
    SharedOrMyDraftsParam as SharedOrMyDraftsParam,
    StatusParam as StatusParam,
)
from .sort import VerifiedRecordsSortParam as VerifiedRecordsSortParam

type _Link = ExternalLink | EndpointLink | ConditionalLink | Any
type _LinkContext = _LinkKeys | dict[str, Any]
type _Links = Mapping[str, _Link]

def is_draft_and_has_review(record: Draft | Record, ctx: _LinkContext) -> bool | AttrProxy | None: ...
def is_record_and_has_doi(record: Draft | Record, ctx: _LinkContext) -> bool: ...
def is_published(record: Draft | Record, ctx: _LinkContext) -> bool: ...
def is_record_or_draft_and_has_parent_doi(record: Draft | Record, ctx: _LinkContext) -> bool: ...
def has_doi(record: Draft | _Record, ctx: _LinkContext) -> bool: ...
def is_iiif_compatible(file_: FileRecord, ctx: _LinkContext) -> bool: ...
def archive_download_enabled(record: Draft | Record, ctx: _LinkContext) -> bool: ...
def _groups_enabled(record: Draft | Record, ctx: _LinkContext) -> bool: ...
def is_datacite_test(record: Draft | Record, ctx: _LinkContext) -> bool: ...
def lock_edit_published_files(
    service: RDMRecordService, identity: Identity, record: RDMRecord | None = None, draft: RDMDraft | None = None
) -> bool: ...
def has_image_files(record: Draft | Record, ctx: _LinkContext) -> bool | None: ...
def record_thumbnail_sizes() -> list[int]: ...
def get_record_thumbnail_file(record: Draft | Record, **kwargs: Any) -> str: ...

class RDMSearchOptions(SearchOptions, SearchOptionsMixin):
    verified_sorting_enabled: bool
    facets: Mapping[str, Facet]
    params_interpreters_cls: Sequence[type[ParamInterpreter] | partial[Any]]

class RDMCommunityRecordSearchOptions(RDMSearchOptions):
    verified_sorting_enabled: bool

class RDMSearchDraftsOptions(SearchDraftsOptions, SearchOptionsMixin):
    facets: Mapping[str, Facet]
    params_interpreters_cls: list[partial[AllVersionsParam] | type[ParamInterpreter]]

class RDMSearchVersionsOptions(SearchVersionsOptions, SearchOptionsMixin):
    params_interpreters_cls: list[type[ParamInterpreter]]

class RecordPIDLink(ExternalLink):
    def vars(self, record: Draft | Record, vars: dict[str, Identity | str]) -> None: ...

class ThumbnailLinks:
    link_for_thumbnail: EndpointLink
    _sizes: Incomplete
    _when_func: Callable[[RDMDraft | RDMRecord, dict[str, Any]], bool | None]

    def __init__(
        self,
        sizes: Incomplete | None = None,
        when: Callable[[RDMDraft | RDMRecord, dict[str, Any]], bool | None] | None = None,
    ) -> None: ...
    def should_render(self, obj: Draft | Record, context: _LinkContext) -> bool: ...
    def expand(self, obj: Draft | Record, context: _LinkContext) -> dict[str, str]: ...

record_doi_link: ConditionalLink

def vars_preview_html(drafcord: Draft | Record, vars: dict[str, Identity | str]) -> None: ...
def get_pid_value(drafcord: Draft | Record) -> str: ...
def is_record_or_draft(drafcord: Draft | Record) -> str: ...
def get_iiif_uuid_of_drafcord_from_file_drafcord(file_drafcord: FileRecord, vars: dict[str, Identity | str]) -> str: ...
def get_iiif_uuid_of_file_drafcord(file_drafcord: FileRecord, vars: dict[str, Identity | str]) -> str: ...
def get_iiif_uuid_of_drafcord(drafcord: Draft | Record, vars: dict[str, Identity | str]) -> str: ...
def vars_self_iiif(drafcord: Draft | Record, vars: dict[str, Identity | str]) -> None: ...
def is_container(file_: FileRecord, ctx: _LinkContext) -> bool: ...

class RDMRecordCommunitiesConfig(ServiceConfig, ConfiguratorMixin):
    service_id: str
    record_cls: type[RDMRecord]
    draft_cls: type[RDMDraft]
    permission_policy_cls: type[BasePermissionPolicy]
    schema: type[RecordCommunitiesSchema]
    communities_schema: type[CommunitiesSchema]
    indexer_cls: type[RecordIndexer]
    indexer_queue_name: str
    index_dumper: Dumper | None
    max_number_of_additions: int
    max_number_of_removals: int
    components: Sequence[type[BaseServiceComponent]]

class RDMRecordRequestsConfig(ServiceConfig, ConfiguratorMixin):
    request_record_cls: type[RDMRecord]
    service_id: str
    permission_policy_cls: type[BasePermissionPolicy]
    result_item_cls: type[RequestItem]
    result_list_cls: type[RequestList]
    search: type[RequestSearchOptions]
    record_cls: type[_Request]
    schema: type[Schema] | None
    indexer_queue_name: str
    index_dumper: Dumper | None

class WithFileLinks(type):
    container_item_links_item: dict[str, EndpointLink]
    file_links_list: dict[str, EndpointLink]
    file_links_item: dict[str, EndpointLink]

    def __init__(cls, *args: Any, **kwargs: Any) -> None: ...

class FileServiceConfig(BaseFileServiceConfig, ConfiguratorMixin, metaclass=WithFileLinks):
    name_of_file_blueprint: str
    allow_archive_download: bool
    file_extractors: list[ZipExtractor]

class RDMFileRecordServiceConfig(FileServiceConfig, ConfiguratorMixin):
    record_cls: type[RDMRecord]
    permission_policy_cls: type[BasePermissionPolicy]
    max_files_count: int
    allow_upload: bool
    name_of_file_blueprint: str
    file_schema: type[FileSchema]
    components: Sequence[type[BaseServiceComponent]]

class RDMRecordServiceConfig(RecordServiceConfig, ConfiguratorMixin):
    record_cls: type[RDMRecord]
    draft_cls: type[RDMDraft]
    schema: type[Schema] | None
    schema_parent: type[RDMParentSchema]
    schema_access_settings: type[AccessSettingsSchema]
    schema_secret_link: type[SecretLinkSchema]
    schema_grant: type[GrantSchema]
    schema_grants: type[GrantsSchema]
    schema_request_access: type[RequestAccessSchema]
    schema_tombstone: type[TombstoneSchema]
    schema_quota: type[QuotaSchema]
    schema_user_quota: type[UserQuotaSchema]
    permission_policy_cls: type[BasePermissionPolicy]
    deletion_policy: type[PolicyEvaluator]
    file_modification_policy: type[PolicyEvaluator]
    quota_increase_policy: type[PolicyEvaluator]
    new_version_review_policy: Any
    link_result_item_cls: type[SecretLinkItem]
    link_result_list_cls: type[SecretLinkList]
    grant_result_item_cls: type[GrantItem]
    grant_result_list_cls: type[GrantList]
    result_list_cls: type[RDMRecordList]
    revision_result_list_cls: type[RDMRecordRevisionsList]
    default_files_enabled: bool
    default_media_files_enabled: bool
    lock_edit_published_files: Callable[..., bool]
    search: type[_SearchOptions]
    search_drafts: type[SearchDraftsOptions]
    search_versions: type[SearchVersionsOptions]
    pids_providers: dict[str, dict[str, Any]]
    pids_required: list[str]
    parent_pids_providers: dict[str, dict[str, Any]]
    parent_pids_required: list[str]
    parent_pids_conditional: dict[str, Callable[..., bool]]
    components: Sequence[type[BaseServiceComponent]]
    links_item: _Links
    nested_links_item: list[NestedLinks]
    record_file_processors: Sequence[RecordFilesProcessor]

class RDMCommunityRecordsConfig(BaseRecordServiceConfig, ConfiguratorMixin):
    service_id: str
    record_cls: type[RDMRecord]
    community_cls: type[Community]
    permission_policy_cls: type[BasePermissionPolicy]
    search: type[_SearchOptions]
    search_versions: type[_SearchOptions]
    community_record_schema: type[CommunityRecordsSchema]
    schema: type[Schema] | None
    max_number_of_removals: int
    links_search_community_records: dict[str, EndpointLink]
    links_item: Mapping[str, Any]

class RDMRecordMediaFilesServiceConfig(RDMRecordServiceConfig):
    service_id: str
    record_cls: type[RDMRecordMediaFiles]
    draft_cls: type[RDMDraftMediaFiles]
    components: Sequence[type[BaseServiceComponent]]

class RDMMediaFileRecordServiceConfig(FileServiceConfig, ConfiguratorMixin):
    record_cls: type[RDMRecordMediaFiles]
    permission_policy_cls: type[BasePermissionPolicy]
    permission_action_prefix: str
    max_files_count: int
    allow_upload: bool
    name_of_file_blueprint: str
    file_schema: type[FileSchema]

class RDMFileDraftServiceConfig(FileServiceConfig, ConfiguratorMixin):
    service_id: str
    record_cls: type[RDMDraft]
    permission_action_prefix: str
    permission_policy_cls: type[BasePermissionPolicy]
    max_files_count: int
    name_of_file_blueprint: str
    file_schema: type[FileSchema]
    components: Sequence[type[BaseServiceComponent]]

class RDMMediaFileDraftServiceConfig(FileServiceConfig, ConfiguratorMixin):
    service_id: str
    record_cls: type[RDMDraftMediaFiles]
    permission_action_prefix: str
    permission_policy_cls: type[BasePermissionPolicy]
    max_files_count: int
    name_of_file_blueprint: str
    file_schema: type[FileSchema]
