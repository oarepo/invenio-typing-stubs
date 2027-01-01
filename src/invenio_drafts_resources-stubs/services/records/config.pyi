# Written by rpte-stubs. Put changes into stubs.toml, not here. c877e2724a6c30e5
from collections.abc import Callable, Mapping, Sequence
from functools import partial
from typing import Any

from _typeshed import Incomplete
from flask_principal import Identity
from invenio_drafts_resources.records.api import Draft, Record
from invenio_drafts_resources.services.records.service import RecordService
from invenio_i18n import lazy_gettext as _
from invenio_indexer.api import RecordIndexer as RecordIndexer
from invenio_records_permissions.policies.base import BasePermissionPolicy
from invenio_records_resources.records.api import Record as _Record
from invenio_records_resources.services import (
    ConditionalLink as ConditionalLink,
    RecordServiceConfig as RecordServiceConfigBase,
    SearchOptions as SearchOptionsBase,
)
from invenio_records_resources.services.base.components import BaseServiceComponent
from invenio_records_resources.services.base.links import EndpointLink, ExternalLink, _LinkKeys
from invenio_records_resources.services.records.links import (
    RecordEndpointLink as RecordEndpointLink,
    pagination_endpoint_links as pagination_endpoint_links,
)
from invenio_records_resources.services.records.params.base import ParamInterpreter
from marshmallow.schema import Schema

from .components import DraftMetadataComponent as DraftMetadataComponent, PIDComponent as PIDComponent
from .permissions import RecordPermissionPolicy as RecordPermissionPolicy
from .schema import ParentSchema as ParentSchema, RecordSchema as RecordSchema
from .search_params import AllVersionsParam as AllVersionsParam

type _Link = ExternalLink | EndpointLink | ConditionalLink | Any
type _LinkContext = _LinkKeys | dict[str, Any]
type _Links = Mapping[str, _Link]

def is_draft(record: Draft | Record, ctx: _LinkContext) -> bool: ...
def is_record(record: Draft | Record, ctx: _LinkContext) -> bool: ...
@staticmethod
def lock_edit_published_files(
    service: RecordService, identity: Identity, record: _Record | None = None, draft: Draft | None = None
) -> bool: ...

class SearchOptions(SearchOptionsBase):
    sort_options: Mapping[str, Mapping[str, Any]]
    params_interpreters_cls: Sequence[type[ParamInterpreter] | partial[Any]]

class SearchDraftsOptions(SearchOptions):
    sort_default: str
    sort_default_no_query: str
    sort_options: Mapping[str, Mapping[str, Any]]
    params_interpreters_cls: Sequence[partial[Incomplete] | type[ParamInterpreter]]

class SearchVersionsOptions(SearchOptions):
    sort_default: str
    sort_default_no_query: str
    sort_options: Mapping[str, Mapping[str, Any]]
    facets_options: dict[str, dict[Incomplete, Incomplete]]
    params_interpreters_cls: Sequence[type[ParamInterpreter]]

class RecordServiceConfig(RecordServiceConfigBase):
    permission_policy_cls: type[BasePermissionPolicy]
    draft_cls: type[Draft] | None
    draft_indexer_cls: type[RecordIndexer]
    draft_indexer_queue_name: str
    schema: type[Schema] | None
    schema_parent: type[ParentSchema]
    search: type[SearchOptionsBase]
    search_drafts: type[SearchDraftsOptions]
    search_versions: type[SearchVersionsOptions]
    components: Sequence[type[BaseServiceComponent]]
    default_files_enabled: bool
    default_media_files_enabled: bool
    lock_edit_published_files: Callable[..., bool]
    links_item: _Links
    links_search: _Links
    links_search_drafts: _Links
    links_search_versions: _Links
