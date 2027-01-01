# Written by rpte-stubs. Put changes into stubs.toml, not here. db6ad6612cf8e823
from collections.abc import Iterator
from typing import Any

from flask_principal import Identity
from invenio_collections.api import Collection, CollectionTree
from invenio_records_resources.services.base.links import LinksTemplate
from invenio_records_resources.services.base.results import (
    ServiceItemResult as ServiceItemResult,
    ServiceListResult as ServiceListResult,
)
from invenio_records_resources.services.records.results import RecordList
from invenio_records_resources.services.records.schema import ServiceSchemaWrapper
from opensearch_dsl.query import Bool, QueryString

type _JSON = dict[str, Any]

class CollectionItem(ServiceItemResult):
    _identity: Identity
    _collection: Collection
    _schema: ServiceSchemaWrapper
    _links_tpl: LinksTemplate

    def __init__(
        self, identity: Identity, collection: Collection, schema: ServiceSchemaWrapper, links_tpl: LinksTemplate
    ) -> None: ...
    def to_dict(self) -> _JSON: ...
    @property
    def breadcrumbs(self) -> list[dict[str, str | None]]: ...
    @property
    def query(self) -> QueryString | Bool: ...

class CollectionList(ServiceListResult):
    _identity: Identity
    _collections: list[Collection]
    _schema: ServiceSchemaWrapper
    _links_tpl: LinksTemplate | None
    _links_item_tpl: LinksTemplate

    def __init__(
        self,
        identity: Identity,
        collections: list[Collection],
        schema: ServiceSchemaWrapper,
        links_tpl: LinksTemplate | None,
        links_item_tpl: LinksTemplate,
    ) -> None: ...
    def to_dict(self) -> _JSON: ...
    def __iter__(self) -> Iterator[CollectionItem]: ...

class CollectionTreeItem(ServiceItemResult):
    _identity: Identity
    _tree: CollectionTree
    _links_item_tpl: LinksTemplate
    _schema: ServiceSchemaWrapper
    _collection_schema: ServiceSchemaWrapper

    def __init__(
        self,
        identity: Identity,
        tree: CollectionTree,
        links_item_tpl: LinksTemplate,
        schema: ServiceSchemaWrapper,
        collection_schema: ServiceSchemaWrapper,
    ) -> None: ...
    def to_dict(self) -> _JSON: ...

class CollectionSearchPreview:
    MAX_HITS: int
    METADATA_FIELDS: tuple[str, str, str, str]
    _result: RecordList

    def __init__(self, search_result: RecordList) -> None: ...
    @property
    def total(self) -> int: ...
    def to_dict(self) -> _JSON: ...

class CollectionTreeList:
    _identity: Identity
    _trees: list[CollectionTree]
    _links_item_tpl: LinksTemplate
    _tree_schema: ServiceSchemaWrapper
    _collection_schema: ServiceSchemaWrapper

    def __init__(
        self,
        identity: Identity,
        trees: list[CollectionTree],
        links_item_tpl: LinksTemplate,
        tree_schema: ServiceSchemaWrapper,
        collection_schema: ServiceSchemaWrapper,
    ) -> None: ...
    def to_dict(self) -> _JSON: ...
    def __iter__(self) -> Iterator[CollectionTree]: ...
