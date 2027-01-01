# Written by rpte-stubs. Put changes into stubs.toml, not here. 22be932a53f67323
from typing import Any, Self

from invenio_db import db as db
from invenio_records.systemfields import ModelField as ModelField
from invenio_search.engine import dsl as dsl
from opensearch_dsl.query import Bool, QueryString
from werkzeug.utils import cached_property

from .errors import CollectionNotFound as CollectionNotFound, CollectionTreeNotFound as CollectionTreeNotFound
from .models import Collection as CollectionModel, CollectionTree as CollectionTreeModel

class Collection:
    model_cls: type[CollectionModel]
    id: ModelField
    path: ModelField
    ctree_id: ModelField
    order: ModelField
    title: ModelField
    slug: ModelField
    depth: ModelField
    search_query: ModelField
    num_records: ModelField
    model: CollectionModel
    max_depth: int

    def __init__(self, model: CollectionModel | None = None, max_depth: int = 2) -> None: ...
    @classmethod
    def create(
        cls,
        slug: str,
        title: str,
        search_query: str,
        ctree: CollectionTree | None = None,
        parent: Collection | None = None,
        order: int | None = None,
        depth: int = 2,
    ) -> Self: ...
    @classmethod
    def read(
        cls, *, id_: int | None = None, slug: str | None = None, ctree_id: int | None = None, depth: int = 2
    ) -> Collection: ...
    @classmethod
    def read_many(cls, ids_: list[int], depth: int = 2) -> list[Collection]: ...
    @classmethod
    def read_all(cls, depth: int = 2) -> list[Collection]: ...
    def update(self, **kwargs: Any) -> Self: ...
    def extend_query(self, search_query: str) -> Bool: ...
    def add(self, slug: str, title: str, search_query: str, order: int | None = None, depth: int = 2) -> Self: ...
    @property
    def collection_tree(self) -> CollectionTree: ...
    @property
    def query(self) -> QueryString: ...
    @cached_property
    def ancestors(self) -> list[Collection]: ...
    @cached_property
    def subcollections(self) -> list[Collection]: ...
    @cached_property
    def children(self) -> list[Collection]: ...
    def split_path_to_ids(self) -> list[int]: ...
    def get_children(self) -> list[Collection]: ...
    def get_subcollections(self) -> list[Collection]: ...
    def __repr__(self) -> str: ...
    def __eq__(self, value: object) -> bool: ...

class CollectionTree:
    model_cls: type[CollectionTreeModel]
    id: ModelField
    title: ModelField
    slug: ModelField
    namespace_id: ModelField
    order: ModelField
    model: CollectionTreeModel | None
    max_depth: int

    def __init__(self, model: CollectionTreeModel | None = None, max_depth: int = 2) -> None: ...
    @classmethod
    def create(cls, title: str, slug: str, namespace_id: str | None = None, order: int | None = None) -> Self: ...
    @classmethod
    def resolve(
        cls, id_: int | str | None = None, slug: str | None = None, namespace_id: str | None = None, depth: int = 2
    ) -> CollectionTree: ...
    def update(self, **kwargs: Any) -> Self: ...
    def delete_all_collections(self) -> None: ...
    @cached_property
    def collections(self) -> list[Collection]: ...
    @classmethod
    def get_namespace_trees(cls, namespace_id: str, depth: int = 2) -> list[CollectionTree]: ...
