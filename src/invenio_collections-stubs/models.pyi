# Written by rpte-stubs. Put changes into stubs.toml, not here. 6c1bc4c182d973c4
from typing import Any, Self
from uuid import UUID

from flask_sqlalchemy.query import Query
from invenio_db import db as db
from invenio_i18n import gettext as _
from sqlalchemy.orm.attributes import InstrumentedAttribute
from sqlalchemy.orm.collections import InstrumentedList
from sqlalchemy.sql.schema import UniqueConstraint as _UniqueConstraint

from .errors import DuplicateSlugError as DuplicateSlugError

class CollectionTree(db.Model, db.Timestamp):
    __tablename__: str
    __table_args__: tuple[_UniqueConstraint]
    id: InstrumentedAttribute[int]
    namespace_id: InstrumentedAttribute[UUID | None]
    title: InstrumentedAttribute[str]
    order: InstrumentedAttribute[int | None]
    slug: InstrumentedAttribute[str]
    collections: InstrumentedAttribute[InstrumentedList[Collection]]

    @classmethod
    def create(
        cls, title: str, slug: str, namespace_id: str | None = None, order: int | None = None
    ) -> CollectionTree: ...
    @classmethod
    def get(cls, id_: int | str) -> CollectionTree | None: ...
    @classmethod
    def get_by_slug(cls, slug: str, namespace_id: str) -> CollectionTree | None: ...
    @classmethod
    def get_namespace_trees(cls, namespace_id: str) -> Query: ...
    @classmethod
    def get_collections(cls, model: CollectionTree, max_depth: int) -> Query: ...
    def update(self, **kwargs: Any) -> Self: ...

class Collection(db.Model, db.Timestamp):
    __tablename__: str
    __table_args__: tuple[_UniqueConstraint]
    id: InstrumentedAttribute[int]
    slug: InstrumentedAttribute[str]
    path: InstrumentedAttribute[str]
    tree_id: InstrumentedAttribute[int]
    title: InstrumentedAttribute[str]
    search_query: InstrumentedAttribute[str]
    order: InstrumentedAttribute[int | None]
    depth: InstrumentedAttribute[int]
    num_records: InstrumentedAttribute[int]
    collection_tree: InstrumentedAttribute[CollectionTree]

    @classmethod
    def create(
        cls, slug: str, path: str, title: str, search_query: str, ctree_or_id: CollectionTree, **kwargs: Any
    ) -> Collection: ...
    @classmethod
    def get(cls, id_: int) -> Collection: ...
    @classmethod
    def get_by_slug(cls, slug: str, tree_id: int) -> Collection: ...
    @classmethod
    def read_many(cls, ids_: list[int]) -> Query: ...
    @classmethod
    def read_all(cls) -> Query: ...
    def update(self, **kwargs: Any) -> Self: ...
    @classmethod
    def get_children(cls, model: Collection) -> Query: ...
    @classmethod
    def get_subcollections(cls, model: Collection, max_depth: int) -> Query: ...
