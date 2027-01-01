# Written by rpte-stubs. Put changes into stubs.toml, not here. a8e94776489a9245
from typing import Any

from flask_principal import Identity
from invenio_collections.services.config import CollectionServiceConfig
from invenio_db import db as db
from invenio_db.uow import ModelDeleteOp as ModelDeleteOp, UnitOfWork
from invenio_records_resources.services import (
    LinksTemplate as LinksTemplate,
    ServiceSchemaWrapper as ServiceSchemaWrapper,
)
from invenio_records_resources.services.base import Service as Service
from invenio_records_resources.services.records.results import RecordList
from invenio_records_resources.services.records.service import RecordService
from invenio_records_resources.services.uow import ModelCommitOp as ModelCommitOp, unit_of_work as unit_of_work
from invenio_search.engine import dsl as dsl

from ..api import Collection as Collection, CollectionTree as CollectionTree
from ..errors import (
    CollectionHasChildren as CollectionHasChildren,
    CollectionNotFound as CollectionNotFound,
    CollectionTreeHasCollections as CollectionTreeHasCollections,
    CollectionTreeNotFound as CollectionTreeNotFound,
    DuplicateSlugError as DuplicateSlugError,
    LogoNotFoundError as LogoNotFoundError,
    MaxCollectionsExceeded as MaxCollectionsExceeded,
    MaxDepthExceeded as MaxDepthExceeded,
    MaxTreesExceeded as MaxTreesExceeded,
)
from .results import (
    CollectionItem as CollectionItem,
    CollectionList as CollectionList,
    CollectionSearchPreview as CollectionSearchPreview,
    CollectionTreeItem as CollectionTreeItem,
    CollectionTreeList as CollectionTreeList,
)
from .schema import BatchReorderSchema as BatchReorderSchema, validate_search_query as validate_search_query

type _JSON = dict[str, Any]

class CollectionsService(Service):
    config: CollectionServiceConfig
    records_service: RecordService

    def __init__(self, config: CollectionServiceConfig, records_service: RecordService) -> None: ...

    collection_cls: type[Collection]

    def _resolve_tree(
        self, tree_id: int | str | None = None, tree_slug: str | None = None, namespace_id: str | None = None
    ) -> tuple[CollectionTree, str]: ...
    def _validate_tree_limit(self, namespace_id: str) -> None: ...
    def _validate_collection_limit(self, tree_id: int) -> None: ...
    @property
    def collection_schema(self) -> ServiceSchemaWrapper: ...
    @property
    def collection_tree_cls(self) -> type[CollectionTree]: ...
    @property
    def collection_tree_schema(self) -> ServiceSchemaWrapper: ...
    @property
    def links_item_tpl(self) -> LinksTemplate: ...
    def create(
        self,
        identity: Identity,
        data: _JSON,
        namespace_id: str | None = None,
        tree_slug: str | None = None,
        tree_id: int | str | None = None,
        uow: UnitOfWork | None = None,
        **kwargs: Any,
    ) -> CollectionItem: ...
    def read(
        self,
        identity: Identity | None = None,
        *,
        id_: int | None = None,
        slug: str | None = None,
        namespace_id: str | None = None,
        tree_slug: str | None = None,
        tree_id: int | str | None = None,
        depth: int = 2,
        **kwargs: Any,
    ) -> CollectionItem: ...
    def list_trees(self, identity: Identity, namespace_id: str, **kwargs: Any) -> CollectionTreeList: ...
    def add(
        self,
        identity: Identity,
        slug: str,
        data: _JSON,
        namespace_id: str | None = None,
        tree_slug: str | None = None,
        tree_id: int | str | None = None,
        uow: UnitOfWork | None = None,
        **kwargs: Any,
    ) -> CollectionItem: ...
    def update(
        self,
        identity: Identity,
        collection_or_id: int | Collection | None = None,
        data: _JSON | None = None,
        slug: str | None = None,
        tree_slug: str | None = None,
        namespace_id: str | None = None,
        uow: UnitOfWork | None = None,
    ) -> CollectionItem: ...
    def delete(
        self,
        identity: Identity,
        slug: str,
        tree_slug: str | None = None,
        namespace_id: str | None = None,
        ctree_id: int | str | None = None,
        cascade: bool = False,
        uow: UnitOfWork | None = None,
    ) -> bool: ...
    def read_logo(self, identity: Identity, slug: str) -> str: ...
    def read_many(self, identity: Identity, ids_: list[int], depth: int = 2) -> CollectionList: ...
    def read_all(self, identity: Identity, depth: int = 2) -> CollectionList: ...
    def search_collection_records(
        self, identity: Identity, collection_or_id: int | Collection, params: _JSON | None = None
    ) -> RecordList: ...
    def preview_collection_records(
        self,
        identity: Identity,
        tree_slug: str,
        namespace_id: str,
        slug: str | None = None,
        data: _JSON | None = None,
        params: _JSON | None = None,
    ) -> CollectionSearchPreview: ...
    def read_tree(
        self,
        identity: Identity,
        namespace_id: str | None = None,
        tree_slug: str | None = None,
        ctree_id: int | str | None = None,
        depth: int = 2,
    ) -> CollectionTreeItem: ...
    def create_tree(
        self, identity: Identity, data: _JSON, namespace_id: str, uow: UnitOfWork | None = None
    ) -> CollectionTreeItem: ...
    def update_tree(
        self,
        identity: Identity,
        data: _JSON,
        tree_slug: str | None = None,
        tree_id: int | str | None = None,
        namespace_id: str | None = None,
        uow: UnitOfWork | None = None,
    ) -> CollectionTreeItem: ...
    def delete_tree(
        self,
        identity: Identity,
        tree_slug: str | None = None,
        namespace_id: str | None = None,
        ctree_id: int | str | None = None,
        cascade: bool = False,
        uow: UnitOfWork | None = None,
    ) -> bool: ...
    def reorder_trees(
        self, identity: Identity, namespace_id: str, data: _JSON, uow: UnitOfWork | None = None
    ) -> dict[str, Any]: ...
    def reorder_collections(
        self, identity: Identity, namespace_id: str, tree_slug: str, data: _JSON, uow: UnitOfWork | None = None
    ) -> dict[str, Any]: ...
