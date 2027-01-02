# Written by rpte-stubs. Put changes into stubs.toml, not here. 5379147b1893c33b
from typing import Any

from _typeshed import Incomplete
from opensearchpy.client import OpenSearch
from six import add_metaclass

from .connections import get_connection as get_connection
from .exceptions import IllegalOperation as IllegalOperation, ValidationException as ValidationException
from .field import Field as Field
from .index import Index as Index
from .mapping import Mapping as Mapping
from .search import Search as Search
from .utils import (
    DOC_META_FIELDS as DOC_META_FIELDS,
    META_FIELDS as META_FIELDS,
    ObjectBase as ObjectBase,
    merge as merge,
)

type _Client = OpenSearch | str

class MetaField(object):
    args: Incomplete
    kwargs: Incomplete

    def __init__(self, *args: Any, **kwargs: Any) -> None: ...

class DocumentMeta(type):
    def __new__(cls, name: str, bases: tuple[type, ...], attrs: dict[str, Any]) -> type[Document | InnerDoc]: ...

class IndexMeta(DocumentMeta):
    _document_initialized: bool

    def __new__(cls, name: str, bases: tuple[type, ...], attrs: dict[str, Any]) -> type[Document]: ...
    @classmethod
    def construct_index(cls, opts: Incomplete, bases: Incomplete) -> Incomplete | Index: ...

class DocumentOptions(object):
    mapping: Mapping

    def __init__(self, name: str, bases: tuple[type[ObjectBase]], attrs: dict[str, Any]) -> None: ...
    @property
    def name(self) -> Incomplete: ...

@add_metaclass(DocumentMeta)
class InnerDoc(ObjectBase):
    @classmethod
    def from_opensearch(cls, data: Incomplete, data_only: bool = False) -> Incomplete: ...

@add_metaclass(IndexMeta)
class Document(ObjectBase):
    @classmethod
    def _matches(cls, hit: Incomplete) -> Incomplete | bool: ...
    @classmethod
    def _get_using(cls, using: _Client | None = None) -> Incomplete: ...
    @classmethod
    def _get_connection(cls, using: _Client | None = None) -> Incomplete: ...
    @classmethod
    def _default_index(cls, index: Incomplete | None = None) -> Incomplete: ...
    @classmethod
    def init(cls, index: Incomplete | None = None, using: _Client | None = None) -> None: ...
    def _get_index(self, index: Incomplete | None = None, required: bool = True) -> Incomplete: ...
    def __repr__(self) -> str: ...
    @classmethod
    def search(cls, using: _Client | None = None, index: Incomplete | None = None) -> Search: ...
    @classmethod
    def get(
        cls, id: Incomplete, using: _Client | None = None, index: Incomplete | None = None, **kwargs: Any
    ) -> Incomplete | None: ...
    @classmethod
    def exists(
        cls, id: Incomplete, using: _Client | None = None, index: Incomplete | None = None, **kwargs: Any
    ) -> Incomplete: ...
    @classmethod
    def mget(
        cls,
        docs: Incomplete,
        using: _Client | None = None,
        index: Incomplete | None = None,
        raise_on_error: bool = True,
        missing: str = "none",
        **kwargs: Any,
    ) -> Incomplete: ...
    def delete(self, using: _Client | None = None, index: Incomplete | None = None, **kwargs: Any) -> None: ...
    def to_dict(
        self, include_meta: bool = False, skip_empty: bool = True
    ) -> Incomplete | dict[Incomplete, Incomplete]: ...
    def update(
        self,
        using: _Client | None = None,
        index: Incomplete | None = None,
        detect_noop: bool = True,
        doc_as_upsert: bool = False,
        refresh: bool = False,
        retry_on_conflict: Incomplete | None = None,
        script: Incomplete | None = None,
        script_id: Incomplete | None = None,
        scripted_upsert: bool = False,
        upsert: Incomplete | None = None,
        return_doc_meta: bool = False,
        **fields: Any,
    ) -> Incomplete: ...
    def save(
        self,
        using: _Client | None = None,
        index: Incomplete | None = None,
        validate: bool = True,
        skip_empty: bool = True,
        return_doc_meta: bool = False,
        **kwargs: Any,
    ) -> Incomplete: ...
