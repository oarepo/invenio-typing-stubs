# Written by rpte-stubs. Put changes into stubs.toml, not here. 03ace53b64dbfa3e
from collections.abc import Callable, Mapping
from typing import Any

from _typeshed import Incomplete
from flask_babel.speaklater import LazyString
from invenio_oaiserver.models import OAISet
from invenio_records_resources.services import ServiceConfig
from invenio_records_resources.services.base import EndpointLink
from invenio_records_resources.services.base.links import ConditionalLink, ExternalLink
from marshmallow.schema import Schema
from sqlalchemy.sql._typing import _ColumnExpressionOrStrLabelArgument
from sqlalchemy.sql.elements import UnaryExpression

from ..services.permissions import OAIPMHServerPermissionPolicy
from ..services.results import OAIMetadataFormatItem, OAIMetadataFormatList, OAISetItem, OAISetList
from .schema import OAIPMHMetadataFormat

type _Link = ExternalLink | EndpointLink | ConditionalLink
type _Links = Mapping[str, _Link]

class SearchOptions:
    sort_default: str
    sort_direction_default: str
    sort_direction_options: dict[
        str,
        dict[
            str, Callable[[_ColumnExpressionOrStrLabelArgument[Incomplete]], UnaryExpression[Incomplete]] | LazyString
        ],
    ]
    sort_options: dict[str, dict[str, Any]]
    pagination_options: dict[str, int]

class OAIPMHServerServiceConfig(ServiceConfig):
    service_id: str
    permission_policy_cls: type[OAIPMHServerPermissionPolicy]
    result_item_cls: type[OAISetItem]
    result_list_cls: type[OAISetList]
    metadata_format_result_item_cls: type[OAIMetadataFormatItem]
    metadata_format_result_list_cls: type[OAIMetadataFormatList]
    record_cls: type[OAISet]
    search: type[SearchOptions]
    schema: type[Schema] | None
    metadata_format_schema: type[OAIPMHMetadataFormat]
    links_item: _Links
    links_search: _Links
