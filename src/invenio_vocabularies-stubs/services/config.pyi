# Written by rpte-stubs. Put changes into stubs.toml, not here. a7bedbb945f46e3a
from collections.abc import Callable, Mapping, Sequence
from functools import partial
from typing import Any

from _typeshed import Incomplete
from flask_babel.speaklater import LazyString
from invenio_i18n import lazy_gettext as _
from invenio_records_permissions.policies.base import BasePermissionPolicy
from invenio_records_resources.services import (
    RecordEndpointLink as RecordEndpointLink,
    RecordServiceConfig as RecordServiceConfig,
    SearchOptions as SearchOptions,
    pagination_endpoint_links as pagination_endpoint_links,
)
from invenio_records_resources.services.base.components import BaseServiceComponent
from invenio_records_resources.services.base.links import ConditionalLink, EndpointLink, ExternalLink, _LinkKeys
from invenio_records_resources.services.records.components import DataComponent as DataComponent
from invenio_records_resources.services.records.params import (
    FilterParam as FilterParam,
    SuggestQueryParser as SuggestQueryParser,
)
from invenio_records_resources.services.records.params.base import ParamInterpreter
from invenio_records_resources.services.records.queryparser.query import QueryParser
from invenio_vocabularies.services.results import VocabularyTypeList
from marshmallow.schema import Schema
from sqlalchemy.sql._typing import _ColumnExpressionOrStrLabelArgument
from sqlalchemy.sql.elements import UnaryExpression

from ..records.api import Vocabulary as Vocabulary
from ..records.models import VocabularyType as VocabularyType
from . import results as results
from .components import PIDComponent as PIDComponent, VocabularyTypeComponent as VocabularyTypeComponent
from .permissions import PermissionPolicy as PermissionPolicy
from .schema import TaskSchema as TaskSchema, VocabularySchema as VocabularySchema

type _Link = ExternalLink | EndpointLink | ConditionalLink | Any
type _LinkContext = _LinkKeys | dict[str, Any]
type _Links = Mapping[str, _Link]
type _QueryParser = type[QueryParser] | partial[Any]

def is_custom_vocabulary_type(vocabulary_type: dict[str, Incomplete], context: _LinkContext) -> bool: ...

class VocabularySearchOptions(SearchOptions):
    params_interpreters_cls: Sequence[type[ParamInterpreter] | partial[Any]]
    suggest_parser_cls: _QueryParser | None
    sort_default: str
    sort_default_no_query: str
    sort_options: Mapping[str, Mapping[str, Any]]

class VocabularyTypeSearchOptions(SearchOptions):
    sort_options: Mapping[str, Mapping[str, Any]]
    sort_default: str
    sort_default_no_query: str
    sort_direction_options: dict[
        str,
        dict[
            str, Callable[[_ColumnExpressionOrStrLabelArgument[Incomplete]], UnaryExpression[Incomplete]] | LazyString
        ],
    ]
    sort_direction_default: str

class VocabulariesServiceConfig(RecordServiceConfig):
    service_id: str
    indexer_queue_name: str
    permission_policy_cls: type[BasePermissionPolicy]
    record_cls: type[Vocabulary]
    schema: type[Schema] | None
    task_schema: type[TaskSchema]
    search: type[SearchOptions]
    components: Sequence[type[BaseServiceComponent]]
    links_item: _Links
    links_search: _Links

class VocabularyTypesServiceConfig(RecordServiceConfig):
    service_id: str
    permission_policy_cls: type[BasePermissionPolicy]
    record_cls: type[VocabularyType]
    schema: type[Schema] | None
    result_list_cls: type[VocabularyTypeList]
    links_item: _Links
    search: type[SearchOptions]
    components: Sequence[type[BaseServiceComponent]]
    links_search: _Links
