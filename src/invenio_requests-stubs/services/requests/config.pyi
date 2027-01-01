# Written by rpte-stubs. Put changes into stubs.toml, not here. b5dbd0840f5eaddb
from collections.abc import Mapping, Sequence
from functools import partial
from typing import Any

from invenio_records.dumpers.base import Dumper
from invenio_records_resources.services import RecordServiceConfig, SearchOptions
from invenio_records_resources.services.base.components import BaseServiceComponent
from invenio_records_resources.services.base.config import (
    ConfiguratorMixin,
    FromConfig,
    FromConfigSearchOptions,
    SearchOptionsMixin,
)
from invenio_records_resources.services.base.links import ConditionalLink, EndpointLink, ExternalLink, _LinkKeys
from invenio_records_resources.services.records.facets.facets import Facet
from invenio_records_resources.services.records.params.base import ParamInterpreter
from invenio_requests.services.requests import facets
from marshmallow.schema import Schema

from ...records.api import Request
from .params import IsOpenParam, ReferenceFilterParam
from .results import RequestItem, RequestList

type _Link = ExternalLink | EndpointLink | ConditionalLink
type _LinkContext = _LinkKeys | dict[str, Any]
type _Links = Mapping[str, _Link]

def _is_action_available(request: Request, context: _LinkContext) -> bool: ...

class RequestSearchOptions(SearchOptions, SearchOptionsMixin):
    params_interpreters_cls: list[partial[ReferenceFilterParam | IsOpenParam] | type[ParamInterpreter]]
    facets: Mapping[str, Facet]

class UserRequestSearchOptions(RequestSearchOptions):
    params_interpreters_cls: list[partial[ReferenceFilterParam | IsOpenParam] | type[ParamInterpreter]]

class RequestsServiceConfig(RecordServiceConfig, ConfiguratorMixin):
    service_id: str
    permission_policy_cls: FromConfig
    result_item_cls: type[RequestItem]
    result_list_cls: type[RequestList]
    search: FromConfigSearchOptions
    search_user_requests: FromConfigSearchOptions
    record_cls: type[Request]
    schema: type[Schema] | None
    indexer_queue_name: str
    index_dumper: Dumper | None
    links_item: _Links
    links_search: _Links
    links_user_requests_search: _Links
    payload_schema_cls: type[Schema] | None
    components: Sequence[type[BaseServiceComponent]]
