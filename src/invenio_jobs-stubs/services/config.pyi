# Written by rpte-stubs. Put changes into stubs.toml, not here. 1765eb0576e30e95
from collections.abc import Callable, Mapping, Sequence
from functools import partial
from typing import Any

from _typeshed import Incomplete
from invenio_i18n import gettext as _
from invenio_jobs.services.results import AppLogsList, Item, JobItem, JobList, List
from invenio_records_permissions.policies.base import BasePermissionPolicy
from invenio_records_resources.records.systemfields import IndexField as IndexField
from invenio_records_resources.services import (
    EndpointLink as EndpointLink,
    pagination_endpoint_links as pagination_endpoint_links,
)
from invenio_records_resources.services.base import ServiceConfig as ServiceConfig
from invenio_records_resources.services.base.components import BaseServiceComponent
from invenio_records_resources.services.base.config import (
    ConfiguratorMixin as ConfiguratorMixin,
    FromConfig as FromConfig,
)
from invenio_records_resources.services.base.links import ConditionalLink, ExternalLink
from invenio_records_resources.services.records.config import SearchOptions as SearchOptionsBase
from marshmallow.schema import Schema
from sqlalchemy.sql._typing import _ColumnExpressionOrStrLabelArgument
from sqlalchemy.sql.elements import UnaryExpression

from ..models import Job as Job, Run as Run, Task as Task
from . import results as results
from .links import (
    JobEndpointLink as JobEndpointLink,
    RunEndpointLink as RunEndpointLink,
    vars_func_set_querystring as vars_func_set_querystring,
)
from .permissions import (
    JobLogsPermissionPolicy as JobLogsPermissionPolicy,
    JobPermissionPolicy as JobPermissionPolicy,
    RunPermissionPolicy as RunPermissionPolicy,
    TasksPermissionPolicy as TasksPermissionPolicy,
)
from .schema import (
    JobLogEntrySchema as JobLogEntrySchema,
    JobSchema as JobSchema,
    RunSchema as RunSchema,
    TaskSchema as TaskSchema,
)

type _Link = ExternalLink | EndpointLink | ConditionalLink | Any
type _Links = Mapping[str, _Link]

class TasksSearchOptions(SearchOptionsBase):
    sort_default: str
    sort_direction_default: str
    sort_direction_options: dict[str, dict[str, partial[list[Task]] | str]]
    sort_options: Mapping[str, Mapping[str, Any]]
    pagination_options: Mapping[str, int]

class TasksServiceConfig(ServiceConfig, ConfiguratorMixin):
    service_id: str
    record_cls: type[Task]
    search: type[SearchOptionsBase]
    schema: type[Schema] | None
    argument_item_cls: type[Item]
    permission_policy_cls: type[BasePermissionPolicy]
    result_list_cls: type[List]
    links_item: _Links
    links_search: _Links

class JobSearchOptions(SearchOptionsBase):
    sort_default: str
    sort_direction_default: str
    sort_direction_options: dict[
        str, dict[str, Callable[[_ColumnExpressionOrStrLabelArgument[Incomplete]], UnaryExpression[Incomplete]] | str]
    ]
    sort_options: Mapping[str, Mapping[str, Any]]
    pagination_options: Mapping[str, int]

class JobsServiceConfig(ServiceConfig, ConfiguratorMixin):
    service_id: str
    record_cls: type[Job]
    search: type[SearchOptionsBase]
    schema: type[Schema] | None
    permission_policy_cls: type[BasePermissionPolicy]
    result_item_cls: type[JobItem]
    result_list_cls: type[JobList]
    links_item: _Links
    links_search: _Links

class RunSearchOptions(SearchOptionsBase):
    sort_default: str
    sort_direction_default: str
    sort_direction_options: dict[
        str, dict[str, Callable[[_ColumnExpressionOrStrLabelArgument[Incomplete]], UnaryExpression[Incomplete]] | str]
    ]
    sort_options: Mapping[str, Mapping[str, Any]]
    pagination_options: Mapping[str, int]

class RunsServiceConfig(ServiceConfig, ConfiguratorMixin):
    service_id: str
    record_cls: type[Run]
    search: type[SearchOptionsBase]
    schema: type[Schema] | None
    permission_policy_cls: type[BasePermissionPolicy]
    result_item_cls: type[Item]
    result_list_cls: type[List]
    links_item: _Links
    links_search: _Links

class JobLogSearchOptions(SearchOptionsBase):
    sort_default: str
    sort_direction_default: str
    sort_default_no_query: str
    sort_direction_options: dict[
        str, dict[str, Callable[[_ColumnExpressionOrStrLabelArgument[Incomplete]], UnaryExpression[Incomplete]] | str]
    ]
    sort_options: Mapping[str, Mapping[str, Any]]

class JobLog:
    index: IndexField

class JobLogServiceConfig(ServiceConfig, ConfiguratorMixin):
    service_id: str
    permission_policy_cls: type[BasePermissionPolicy]
    search: type[SearchOptionsBase]
    schema: type[Schema] | None
    components: Sequence[type[BaseServiceComponent]]
    links_item: _Links
    result_item_cls: type[Item]
    result_list_cls: type[AppLogsList]
    record_cls: type[JobLog]
