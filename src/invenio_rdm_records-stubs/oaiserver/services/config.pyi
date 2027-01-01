# Written by rpte-stubs. Put changes into stubs.toml, not here. 2cff34c592cdb236
from collections.abc import Callable, Mapping
from typing import Any

from _typeshed import Incomplete
from flask_babel.speaklater import LazyString
from invenio_i18n import lazy_gettext as _
from invenio_oaiserver.models import OAISet as OAISet
from invenio_records_permissions.policies.base import BasePermissionPolicy
from invenio_records_resources.services import ServiceConfig as ServiceConfig
from invenio_records_resources.services.base import EndpointLink as EndpointLink
from invenio_records_resources.services.base.links import ConditionalLink, ExternalLink
from invenio_records_resources.services.records.config import SearchOptions as _SearchOptions
from invenio_records_resources.services.records.links import pagination_endpoint_links as pagination_endpoint_links
from marshmallow.schema import Schema
from sqlalchemy.sql._typing import _ColumnExpressionOrStrLabelArgument
from sqlalchemy.sql.elements import UnaryExpression

from ..services.permissions import OAIPMHServerPermissionPolicy as OAIPMHServerPermissionPolicy
from ..services.results import (
    OAIMetadataFormatItem as OAIMetadataFormatItem,
    OAIMetadataFormatList as OAIMetadataFormatList,
    OAISetItem as OAISetItem,
    OAISetList as OAISetList,
)
from .schema import OAIPMHMetadataFormat as OAIPMHMetadataFormat, OAIPMHSetSchema as OAIPMHSetSchema

type _Link = ExternalLink | EndpointLink | ConditionalLink | Any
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
    permission_policy_cls: type[BasePermissionPolicy]
    result_item_cls: type[OAISetItem]
    result_list_cls: type[OAISetList]
    metadata_format_result_item_cls: type[OAIMetadataFormatItem]
    metadata_format_result_list_cls: type[OAIMetadataFormatList]
    record_cls: type[OAISet]
    search: type[_SearchOptions]
    schema: type[Schema] | None
    metadata_format_schema: type[OAIPMHMetadataFormat]
    links_item: _Links
    links_search: _Links
