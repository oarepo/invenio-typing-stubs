# Written by rpte-stubs. Put changes into stubs.toml, not here. e862ff035922dfc9
from collections.abc import Callable, Mapping, Sequence
from functools import partial
from typing import Any

from flask_principal import Identity
from invenio_communities.communities.records.api import Community
from invenio_drafts_resources.services.records.config import (
    RecordServiceConfig,
    SearchDraftsOptions,
    SearchOptions,
    SearchVersionsOptions,
)
from invenio_drafts_resources.services.records.search_params import AllVersionsParam
from invenio_indexer.api import RecordIndexer
from invenio_rdm_records.records.api import (
    RDMFileDraft,
    RDMFileRecord,
    RDMMediaFileDraft,
    RDMMediaFileRecord,
    RDMParent,
)
from invenio_rdm_records.services.services import RDMRecordService
from invenio_records.dumpers.base import Dumper
from invenio_records_resources.services import (
    ConditionalLink,
    EndpointLink,
    ExternalLink,
    FileServiceConfig as BaseFileServiceConfig,
    NestedLinks,
)
from invenio_records_resources.services.base.components import BaseServiceComponent
from invenio_records_resources.services.base.config import (
    ConfiguratorMixin,
    FromConfig,
    FromConfigSearchOptions,
    SearchOptionsMixin,
    ServiceConfig,
)
from invenio_records_resources.services.base.links import _LinkKeys
from invenio_records_resources.services.files.schema import FileSchema
from invenio_records_resources.services.records.config import RecordServiceConfig as BaseRecordServiceConfig
from invenio_records_resources.services.records.facets.facets import Facet
from invenio_records_resources.services.records.params.base import ParamInterpreter
from invenio_requests.records.systemfields.relatedrecord import AttrProxy
from invenio_requests.services.requests import RequestItem, RequestList
from invenio_requests.services.requests.config import RequestSearchOptions
from marshmallow.schema import Schema
from requests.models import Request as _Request
from werkzeug.local import LocalProxy

from ..records import RDMDraft, RDMRecord
from ..records.api import RDMDraftMediaFiles, RDMRecordMediaFiles
from . import facets
from .customizations import FromConfigConditionalPIDs, FromConfigPIDsProviders, FromConfigRequiredPIDs
from .request_policies import (
    FileModificationPolicyEvaluator as FileModificationPolicyEvaluator,
    QuotaIncreasePolicyEvaluator as QuotaIncreasePolicyEvaluator,
    RDMRecordDeletionPolicy as RDMRecordDeletionPolicy,
)
from .result_items import GrantItem, GrantList, SecretLinkItem, SecretLinkList
from .results import RDMRecordList, RDMRecordRevisionsList
from .schemas import RDMParentSchema
from .schemas.community_records import CommunityRecordsSchema
from .schemas.parent.access import (
    AccessSettingsSchema,
    Grant as GrantSchema,
    Grants as GrantsSchema,
    RequestAccessSchema,
    SecretLink as SecretLinkSchema,
)
from .schemas.parent.communities import CommunitiesSchema
from .schemas.quota import QuotaSchema, UserQuotaSchema
from .schemas.record_communities import RecordCommunitiesSchema
from .schemas.tombstone import TombstoneSchema

type _Link = ExternalLink | EndpointLink | ConditionalLink
type _LinkContext = _LinkKeys | dict[str, Any]
type _Links = Mapping[str, _Link]

def is_draft_and_has_review(record: RDMDraft | RDMRecord, ctx: _LinkContext) -> bool | AttrProxy | None: ...
def is_record_and_has_doi(record: RDMDraft | RDMRecord, ctx: _LinkContext) -> bool: ...
def is_published(record: RDMDraft | RDMRecord, ctx: _LinkContext) -> bool: ...
def is_record_or_draft_and_has_parent_doi(record: RDMDraft | RDMRecord, ctx: _LinkContext) -> bool: ...
def has_doi(record: RDMDraft | RDMParent | RDMRecord, ctx: _LinkContext) -> bool: ...
def is_iiif_compatible(
    file_: RDMFileDraft | RDMFileRecord | RDMMediaFileDraft | RDMMediaFileRecord, ctx: _LinkContext
) -> bool: ...
def archive_download_enabled(record: RDMDraft | RDMRecord, ctx: _LinkContext) -> bool: ...
def _groups_enabled(record: RDMDraft | RDMRecord, ctx: _LinkContext) -> bool: ...
def is_datacite_test(record: RDMDraft | RDMRecord, ctx: _LinkContext) -> bool: ...
def lock_edit_published_files(
    service: RDMRecordService, identity: Identity, record: RDMRecord | None = None, draft: RDMDraft | None = None
) -> bool: ...
def has_image_files(record: RDMDraft | RDMRecord, ctx: _LinkContext) -> bool | None: ...
def record_thumbnail_sizes() -> list[int]: ...
def get_record_thumbnail_file(record: RDMDraft | RDMRecord, **kwargs: Any) -> str: ...

class RDMSearchOptions(SearchOptions, SearchOptionsMixin):
    verified_sorting_enabled: bool
    facets: Mapping[str, Facet]
    params_interpreters_cls: list[partial[AllVersionsParam] | type[ParamInterpreter]]

class RDMCommunityRecordSearchOptions(RDMSearchOptions):
    verified_sorting_enabled: bool

class RDMSearchDraftsOptions(SearchDraftsOptions, SearchOptionsMixin):
    facets: Mapping[str, Facet]
    params_interpreters_cls: list[partial[AllVersionsParam] | type[ParamInterpreter]]

class RDMSearchVersionsOptions(SearchVersionsOptions, SearchOptionsMixin):
    params_interpreters_cls: list[partial[AllVersionsParam] | type[ParamInterpreter]]

class RecordPIDLink(ExternalLink):
    def vars(self, record: RDMDraft | RDMRecord, vars: dict[str, Identity | str]) -> None: ...

class ThumbnailLinks:
    link_for_thumbnail: EndpointLink
    _sizes: LocalProxy
    _when_func: Callable[[RDMDraft | RDMRecord, dict[str, Any]], bool | None]

    def __init__(
        self,
        sizes: LocalProxy | None = None,
        when: Callable[[RDMDraft | RDMRecord, dict[str, Any]], bool | None] | None = None,
    ) -> None: ...
    def should_render(self, obj: RDMDraft | RDMRecord, context: _LinkContext) -> bool: ...
    def expand(self, obj: RDMDraft | RDMRecord, context: _LinkContext) -> dict[str, str]: ...

record_doi_link: ConditionalLink

def vars_preview_html(drafcord: RDMDraft | RDMRecord, vars: dict[str, Identity | str]) -> None: ...
def get_pid_value(drafcord: RDMDraft | RDMRecord) -> str: ...
def is_record_or_draft(drafcord: RDMDraft | RDMRecord) -> str: ...
def get_iiif_uuid_of_drafcord_from_file_drafcord(
    file_drafcord: RDMFileDraft | RDMFileRecord | RDMMediaFileDraft | RDMMediaFileRecord,
    vars: dict[str, Identity | str],
) -> str: ...
def get_iiif_uuid_of_file_drafcord(
    file_drafcord: RDMFileDraft | RDMFileRecord | RDMMediaFileDraft | RDMMediaFileRecord,
    vars: dict[str, Identity | str],
) -> str: ...
def get_iiif_uuid_of_drafcord(drafcord: RDMDraft | RDMRecord, vars: dict[str, Identity | str]) -> str: ...
def vars_self_iiif(drafcord: RDMDraft | RDMRecord, vars: dict[str, Identity | str]) -> None: ...
def is_container(
    file_: RDMFileDraft | RDMFileRecord | RDMMediaFileDraft | RDMMediaFileRecord, ctx: _LinkContext
) -> bool: ...

class RDMRecordCommunitiesConfig(ServiceConfig, ConfiguratorMixin):
    service_id: str
    record_cls: FromConfig
    draft_cls: FromConfig
    permission_policy_cls: FromConfig
    schema: type[RecordCommunitiesSchema]
    communities_schema: type[CommunitiesSchema]
    indexer_cls: type[RecordIndexer]
    indexer_queue_name: str
    index_dumper: Dumper | None
    max_number_of_additions: int
    max_number_of_removals: int
    components: FromConfig

class RDMRecordRequestsConfig(ServiceConfig, ConfiguratorMixin):
    request_record_cls: FromConfig
    service_id: str
    permission_policy_cls: FromConfig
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
    allow_archive_download: FromConfig
    file_extractors: FromConfig

class RDMFileRecordServiceConfig(FileServiceConfig, ConfiguratorMixin):
    record_cls: FromConfig
    permission_policy_cls: FromConfig
    max_files_count: FromConfig
    allow_upload: bool
    name_of_file_blueprint: str
    file_schema: type[FileSchema]
    components: Sequence[type[BaseServiceComponent]]

class RDMRecordServiceConfig(RecordServiceConfig, ConfiguratorMixin):
    record_cls: FromConfig
    draft_cls: FromConfig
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
    permission_policy_cls: FromConfig
    deletion_policy: FromConfig
    file_modification_policy: FromConfig
    quota_increase_policy: FromConfig
    new_version_review_policy: FromConfig
    link_result_item_cls: type[SecretLinkItem]
    link_result_list_cls: type[SecretLinkList]
    grant_result_item_cls: type[GrantItem]
    grant_result_list_cls: type[GrantList]
    result_list_cls: type[RDMRecordList]
    revision_result_list_cls: type[RDMRecordRevisionsList]
    default_files_enabled: FromConfig
    default_media_files_enabled: bool
    lock_edit_published_files: FromConfig
    search: FromConfigSearchOptions
    search_drafts: FromConfigSearchOptions
    search_versions: FromConfigSearchOptions
    pids_providers: FromConfigPIDsProviders
    pids_required: FromConfigRequiredPIDs
    parent_pids_providers: FromConfigPIDsProviders
    parent_pids_required: FromConfigRequiredPIDs
    parent_pids_conditional: FromConfigConditionalPIDs
    components: Sequence[type[BaseServiceComponent]]
    links_item: _Links
    nested_links_item: list[NestedLinks]
    record_file_processors: FromConfig

class RDMCommunityRecordsConfig(BaseRecordServiceConfig, ConfiguratorMixin):
    service_id: str
    record_cls: FromConfig
    community_cls: type[Community]
    permission_policy_cls: FromConfig
    search: FromConfigSearchOptions
    search_versions: FromConfigSearchOptions
    community_record_schema: type[CommunityRecordsSchema]
    schema: FromConfig
    max_number_of_removals: int
    links_search_community_records: dict[str, EndpointLink]
    links_item: dict[str, ThumbnailLinks | ConditionalLink | EndpointLink]

class RDMRecordMediaFilesServiceConfig(RDMRecordServiceConfig):
    service_id: str
    record_cls: type[RDMRecordMediaFiles]
    draft_cls: type[RDMDraftMediaFiles]
    components: Sequence[type[BaseServiceComponent]]

class RDMMediaFileRecordServiceConfig(FileServiceConfig, ConfiguratorMixin):
    record_cls: type[RDMRecordMediaFiles]
    permission_policy_cls: FromConfig
    permission_action_prefix: str
    max_files_count: FromConfig
    allow_upload: bool
    name_of_file_blueprint: str
    file_schema: type[FileSchema]

class RDMFileDraftServiceConfig(FileServiceConfig, ConfiguratorMixin):
    service_id: str
    record_cls: FromConfig
    permission_action_prefix: str
    permission_policy_cls: FromConfig
    max_files_count: FromConfig
    name_of_file_blueprint: str
    file_schema: type[FileSchema]
    components: Sequence[type[BaseServiceComponent]]

class RDMMediaFileDraftServiceConfig(FileServiceConfig, ConfiguratorMixin):
    service_id: str
    record_cls: type[RDMDraftMediaFiles]
    permission_action_prefix: str
    permission_policy_cls: FromConfig
    max_files_count: FromConfig
    name_of_file_blueprint: str
    file_schema: type[FileSchema]
