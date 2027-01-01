# Written by rpte-stubs. Put changes into stubs.toml, not here. 598b6baa2c38727d
from collections.abc import Mapping
from typing import Any

from invenio_communities.generators import CommunityOwners as CommunityOwners
from invenio_communities.subcommunities.services.request import SubCommunityRequest as SubCommunityRequest
from invenio_records_permissions.generators import Disable as Disable, SystemProcess as SystemProcess
from invenio_records_permissions.policies import BasePermissionPolicy as BasePermissionPolicy
from invenio_records_permissions.policies.base import _Generators
from invenio_records_resources.services.base.config import (
    ConfiguratorMixin as ConfiguratorMixin,
    FromConfig as FromConfig,
    ServiceConfig as ServiceConfig,
)
from invenio_records_resources.services.base.links import ConditionalLink, EndpointLink, ExternalLink
from invenio_records_resources.services.base.results import ServiceListResult
from invenio_records_resources.services.records.results import RecordItem as RecordItem
from invenio_requests.customizations.request_types import RequestType
from marshmallow.schema import Schema

from .schema import SubcommunityRequestSchema as SubcommunityRequestSchema

type _Link = ExternalLink | EndpointLink | ConditionalLink | Any
type _Links = Mapping[str, _Link]

class SubCommunityPermissionPolicy(BasePermissionPolicy):
    can_request_join: _Generators
    can_read: _Generators
    can_create: _Generators
    can_search: _Generators
    can_update: _Generators
    can_delete: _Generators

class SubCommunityServiceConfig(ServiceConfig, ConfiguratorMixin):
    service_id: str
    permission_policy_cls: type[BasePermissionPolicy]
    result_item_cls: type[RecordItem]
    result_list_cls: type[ServiceListResult] | None
    schema: type[Schema] | None
    request_cls: type[RequestType]
    links_item: _Links
