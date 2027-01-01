# Written by rpte-stubs. Put changes into stubs.toml, not here. 19798709d449dd62
from collections.abc import Callable, Mapping, Sequence
from functools import partial
from typing import Any

from _typeshed import Incomplete
from flask_principal import Identity
from invenio_drafts_resources.records.api import Draft, Record
from invenio_drafts_resources.services.records.service import RecordService
from invenio_indexer.api import RecordIndexer
from invenio_records_resources.records.api import Record as _Record
from invenio_records_resources.services import (
    ConditionalLink,
    RecordServiceConfig as RecordServiceConfigBase,
    SearchOptions as SearchOptionsBase,
)
from invenio_records_resources.services.base.components import BaseServiceComponent
from invenio_records_resources.services.base.links import EndpointLink, ExternalLink, _LinkKeys
from invenio_records_resources.services.records.params.base import ParamInterpreter
from marshmallow.schema import Schema

from .permissions import RecordPermissionPolicy
from .schema import ParentSchema
from .search_params import AllVersionsParam

type _Link = ExternalLink | EndpointLink | ConditionalLink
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
    params_interpreters_cls: list[partial[AllVersionsParam] | type[ParamInterpreter]]

class SearchDraftsOptions(SearchOptions):
    sort_default: str
    sort_default_no_query: str
    sort_options: Mapping[str, Mapping[str, Any]]
    params_interpreters_cls: list[partial[AllVersionsParam] | type[ParamInterpreter]]

class SearchVersionsOptions(SearchOptions):
    sort_default: str
    sort_default_no_query: str
    sort_options: Mapping[str, Mapping[str, Any]]
    facets_options: dict[str, dict[Incomplete, Incomplete]]
    params_interpreters_cls: list[partial[AllVersionsParam] | type[ParamInterpreter]]

class RecordServiceConfig(RecordServiceConfigBase):
    permission_policy_cls: type[RecordPermissionPolicy]
    draft_cls: type[Draft] | None
    draft_indexer_cls: type[RecordIndexer]
    draft_indexer_queue_name: str
    schema: type[Schema] | None
    schema_parent: type[ParentSchema]
    search: type[SearchOptions]
    search_drafts: type[SearchDraftsOptions]
    search_versions: type[SearchVersionsOptions]
    components: Sequence[type[BaseServiceComponent]]
    default_files_enabled: bool
    default_media_files_enabled: bool
    lock_edit_published_files: Callable[[RecordService, Identity, _Record | None, Draft | None], bool]
    links_item: _Links
    links_search: _Links
    links_search_drafts: _Links
    links_search_versions: _Links
