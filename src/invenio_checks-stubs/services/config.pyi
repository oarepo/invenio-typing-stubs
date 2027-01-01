# Written by rpte-stubs. Put changes into stubs.toml, not here. 8b0043ff0b9e7424
from collections.abc import Callable, Mapping
from typing import Any

from _typeshed import Incomplete
from invenio_checks.services.results import Item, List
from invenio_i18n import gettext as _
from invenio_records_permissions.policies.base import BasePermissionPolicy
from invenio_records_resources.services.base import ServiceConfig as ServiceConfig
from invenio_records_resources.services.base.config import (
    ConfiguratorMixin as ConfiguratorMixin,
    FromConfig as FromConfig,
)
from invenio_records_resources.services.base.links import ConditionalLink, EndpointLink, ExternalLink
from invenio_records_resources.services.records.config import SearchOptions as SearchOptionsBase
from marshmallow.schema import Schema
from sqlalchemy.sql._typing import _ColumnExpressionOrStrLabelArgument
from sqlalchemy.sql.elements import UnaryExpression

from ..models import CheckConfig as CheckConfig
from . import results as results
from .permissions import CheckConfigPermissionPolicy as CheckConfigPermissionPolicy
from .schema import CheckConfigSchema as CheckConfigSchema

type _Link = ExternalLink | EndpointLink | ConditionalLink | Any
type _Links = Mapping[str, _Link]

class CheckConfigSearchOptions(SearchOptionsBase):
    sort_default: str
    sort_direction_default: str
    sort_direction_options: dict[
        str, dict[str, Callable[[_ColumnExpressionOrStrLabelArgument[Incomplete]], UnaryExpression[Incomplete]] | str]
    ]
    sort_options: Mapping[str, Mapping[str, Any]]
    pagination_options: Mapping[str, int]

class ChecksConfigServiceConfig(ServiceConfig, ConfiguratorMixin):
    service_id: str
    record_cls: type[CheckConfig]
    search: type[SearchOptionsBase]
    schema: type[Schema] | None
    permission_policy_cls: type[BasePermissionPolicy]
    result_item_cls: type[Item]
    result_list_cls: type[List]
    links_item: _Links
