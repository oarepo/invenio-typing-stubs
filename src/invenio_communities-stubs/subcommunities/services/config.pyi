# Written by rpte-stubs. Put changes into stubs.toml, not here. ddb47f542e6328e0
from collections.abc import Mapping

from invenio_records_permissions.generators import Generator, SameAs
from invenio_records_permissions.policies import BasePermissionPolicy
from invenio_records_resources.services.base.config import ConfiguratorMixin, FromConfig, ServiceConfig
from invenio_records_resources.services.base.links import ConditionalLink, EndpointLink, ExternalLink
from invenio_records_resources.services.base.results import ServiceListResult
from invenio_records_resources.services.records.results import RecordItem
from marshmallow.schema import Schema

type _Link = ExternalLink | EndpointLink | ConditionalLink
type _Links = Mapping[str, _Link]
type _Permission = list[Generator] | SameAs

class SubCommunityPermissionPolicy(BasePermissionPolicy):
    can_request_join: _Permission
    can_read: _Permission
    can_create: _Permission
    can_search: _Permission
    can_update: _Permission
    can_delete: _Permission

class SubCommunityServiceConfig(ServiceConfig, ConfiguratorMixin):
    service_id: str
    permission_policy_cls: type[SubCommunityPermissionPolicy]
    result_item_cls: type[RecordItem]
    result_list_cls: type[ServiceListResult] | None
    schema: type[Schema] | None
    request_cls: FromConfig
    links_item: _Links
