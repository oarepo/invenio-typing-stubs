# Written by rpte-stubs. Put changes into stubs.toml, not here. 500392022eff812a
from collections.abc import Callable, Mapping
from typing import Any

from _typeshed import Incomplete
from invenio_i18n import gettext as _
from invenio_records_permissions.policies.base import BasePermissionPolicy
from invenio_records_resources.services import (
    EndpointLink as EndpointLink,
    RecordServiceConfig as RecordServiceConfig,
    pagination_endpoint_links as pagination_endpoint_links,
)
from invenio_records_resources.services.base.links import ConditionalLink, ExternalLink
from marshmallow.schema import Schema
from sqlalchemy.sql._typing import _ColumnExpressionOrStrLabelArgument
from sqlalchemy.sql.elements import UnaryExpression

from ..records.models import BannerModel as BannerModel
from .permissions import BannersPermissionPolicy as BannersPermissionPolicy
from .results import BannerItem as BannerItem, BannerList as BannerList
from .schemas import BannerSchema as BannerSchema

type _Link = ExternalLink | EndpointLink | ConditionalLink | Any
type _Links = Mapping[str, _Link]

class SearchOptions:
    sort_direction_default: str
    sort_direction_options: dict[
        str, dict[str, Callable[[_ColumnExpressionOrStrLabelArgument[Incomplete]], UnaryExpression[Incomplete]] | str]
    ]
    sort_default: str
    sort_options: dict[str, dict[str, Any]]
    pagination_options: dict[str, int]

class BannerServiceConfig(RecordServiceConfig):
    result_item_cls: type[BannerItem]
    result_list_cls: type[BannerList]
    permission_policy_cls: type[BasePermissionPolicy]
    schema: type[Schema] | None
    search: type[SearchOptions]
    links_item: _Links
    links_search: _Links
    record_cls: type[BannerModel]
