# Written by rpte-stubs. Put changes into stubs.toml, not here. 0a76783d814d11b8
from collections.abc import Mapping
from typing import Any

from invenio_records_permissions.generators import AnyUser as AnyUser, SystemProcess as SystemProcess
from invenio_records_permissions.policies import BasePermissionPolicy as BasePermissionPolicy
from invenio_records_permissions.policies.base import _Generators
from invenio_records_resources.services import EndpointLink as EndpointLink
from invenio_records_resources.services.base import ServiceConfig as ServiceConfig
from invenio_records_resources.services.base.config import (
    ConfiguratorMixin as ConfiguratorMixin,
    FromConfig as FromConfig,
)
from invenio_records_resources.services.base.links import ConditionalLink, ExternalLink
from marshmallow.schema import Schema

from ..api import Collection as Collection, CollectionTree as CollectionTree
from .results import CollectionItem as CollectionItem, CollectionList as CollectionList
from .schema import CollectionSchema as CollectionSchema, CollectionTreeSchema as CollectionTreeSchema

type _Link = ExternalLink | EndpointLink | ConditionalLink | Any
type _Links = Mapping[str, _Link]

class CollectionsPermissionPolicy(BasePermissionPolicy):
    can_read: _Generators
    can_manage_collections: _Generators

class CollectionServiceConfig(ServiceConfig, ConfiguratorMixin):
    result_item_cls: type[CollectionItem]
    result_list_cls: type[CollectionList]
    service_id: str
    permission_policy_cls: type[BasePermissionPolicy]
    schema: type[Schema] | None
    collection_cls: type[Collection]
    collection_tree_cls: type[CollectionTree]
    tree_schema: type[CollectionTreeSchema]
    links_item: _Links
