# Written by rpte-stubs. Put changes into stubs.toml, not here. bfa17a0e83313e6c
from collections.abc import Mapping, Sequence
from functools import partial
from typing import Any

from invenio_records.dumpers.base import Dumper
from invenio_records_permissions.policies.base import BasePermissionPolicy
from invenio_records_resources.services import (
    RecordServiceConfig as RecordServiceConfig,
    SearchOptions as SearchOptions,
    pagination_endpoint_links as pagination_endpoint_links,
)
from invenio_records_resources.services.base.components import BaseServiceComponent
from invenio_records_resources.services.base.config import (
    ConfiguratorMixin as ConfiguratorMixin,
    FromConfig as FromConfig,
    FromConfigSearchOptions as FromConfigSearchOptions,
    SearchOptionsMixin as SearchOptionsMixin,
)
from invenio_records_resources.services.base.links import ConditionalLink, EndpointLink, ExternalLink, _LinkKeys
from invenio_records_resources.services.records.facets.facets import Facet
from invenio_records_resources.services.records.params.base import ParamInterpreter
from invenio_requests.services.requests import facets as facets
from marshmallow.schema import Schema

from ...customizations import RequestActions as RequestActions
from ...records.api import Request as Request
from ..links import (
    ActionsEndpointLinks as ActionsEndpointLinks,
    RequestEndpointLink as RequestEndpointLink,
    RequestListOfCommentsEndpointLink as RequestListOfCommentsEndpointLink,
    RequestTypeDependentEndpointLink as RequestTypeDependentEndpointLink,
)
from ..permissions import PermissionPolicy as PermissionPolicy
from .components import (
    EntityReferencesComponent as EntityReferencesComponent,
    RequestDataComponent as RequestDataComponent,
    RequestLockComponent as RequestLockComponent,
    RequestNumberComponent as RequestNumberComponent,
    RequestPayloadComponent as RequestPayloadComponent,
    RequestReviewersComponent as RequestReviewersComponent,
)
from .params import (
    IsOpenParam as IsOpenParam,
    ReferenceFilterParam as ReferenceFilterParam,
    SharedOrMyRequestsParam as SharedOrMyRequestsParam,
)
from .results import RequestItem as RequestItem, RequestList as RequestList

type _Link = ExternalLink | EndpointLink | ConditionalLink | Any
type _LinkContext = _LinkKeys | dict[str, Any]
type _Links = Mapping[str, _Link]

def _is_action_available(request: Request, context: _LinkContext) -> bool: ...

class RequestSearchOptions(SearchOptions, SearchOptionsMixin):
    params_interpreters_cls: Sequence[type[ParamInterpreter] | partial[Any]]
    facets: Mapping[str, Facet]

class UserRequestSearchOptions(RequestSearchOptions):
    params_interpreters_cls: Sequence[type[ParamInterpreter] | partial[Any]]

class RequestsServiceConfig(RecordServiceConfig, ConfiguratorMixin):
    service_id: str
    permission_policy_cls: type[BasePermissionPolicy]
    result_item_cls: type[RequestItem]
    result_list_cls: type[RequestList]
    search: type[SearchOptions]
    search_user_requests: type[SearchOptions]
    record_cls: type[Request]
    schema: type[Schema] | None
    indexer_queue_name: str
    index_dumper: Dumper | None
    links_item: _Links
    links_search: _Links
    links_user_requests_search: _Links
    payload_schema_cls: type[Schema] | None
    components: Sequence[type[BaseServiceComponent]]
