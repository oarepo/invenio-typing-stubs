# Written by rpte-stubs. Put changes into stubs.toml, not here. 91d244e828caa5e8
from collections.abc import Mapping

from invenio_records_permissions.generators import Generator, SameAs
from invenio_records_permissions.policies import BasePermissionPolicy
from invenio_records_resources.services import EndpointLink
from invenio_records_resources.services.base import ServiceConfig
from invenio_records_resources.services.base.config import ConfiguratorMixin, FromConfig
from invenio_records_resources.services.base.links import ConditionalLink, ExternalLink
from marshmallow.schema import Schema

from ..api import Collection, CollectionTree
from .results import CollectionItem, CollectionList
from .schema import CollectionTreeSchema

type _Link = ExternalLink | EndpointLink | ConditionalLink
type _Links = Mapping[str, _Link]
type _Permission = list[Generator] | SameAs

class CollectionsPermissionPolicy(BasePermissionPolicy):
    can_read: _Permission
    can_manage_collections: _Permission

class CollectionServiceConfig(ServiceConfig, ConfiguratorMixin):
    result_item_cls: type[CollectionItem]
    result_list_cls: type[CollectionList]
    service_id: str
    permission_policy_cls: FromConfig
    schema: type[Schema] | None
    collection_cls: type[Collection]
    collection_tree_cls: type[CollectionTree]
    tree_schema: type[CollectionTreeSchema]
    links_item: _Links
