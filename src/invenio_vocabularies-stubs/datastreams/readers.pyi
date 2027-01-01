# Written by rpte-stubs. Put changes into stubs.toml, not here. 8495034dcdbe888b
from _io import BytesIO, TextIOWrapper
from abc import ABC, abstractmethod
from collections.abc import Iterable, Iterator
from io import BufferedIOBase, IOBase
from re import Pattern
from tarfile import ExFileObject, TarFile
from typing import Any
from zipfile import ZipExtFile, ZipFile

from _typeshed import Incomplete
from lxml.etree import _Element
from rdflib.graph import Graph
from rdflib.namespace import Namespace
from rdflib.term import URIRef

from .errors import ReaderError as ReaderError
from .xml import etree_to_dict as etree_to_dict

class BaseReader(ABC):
    _origin: str | None
    _mode: str

    def __init__(self, origin: str | None = None, mode: str = "r", *args: Any, **kwargs: Any) -> None: ...
    @abstractmethod
    def _iter(self, fp: Incomplete, *args: Any, **kwargs: Any) -> Iterator[Any]: ...
    def read(
        self, item: bytes | str | IOBase | TarFile | ZipFile | None = None, *args: Any, **kwargs: Any
    ) -> Iterator[dict[str, Any]]: ...

class YamlReader(BaseReader):
    def _iter(self, fp: TextIOWrapper, *args: Any, **kwargs: Any) -> Iterator[Any]: ...

class TarReader(BaseReader):
    _regex: Pattern[str] | None

    def __init__(self, *args: Any, mode: str = "r|gz", regex: str | None = None, **kwargs: Any) -> None: ...
    def _iter(self, fp: TarFile, *args: Any, **kwargs: Any) -> Iterator[Any]: ...
    def read(self, item: BytesIO | TarFile | None = None, *args: Any, **kwargs: Any) -> Iterator[ExFileObject]: ...

class SimpleHTTPReader(BaseReader):
    _ids: list[str] | None
    content_type: str | None

    def __init__(
        self,
        origin: str,
        id: str | None = None,
        ids: list[str] | None = None,
        content_type: str | None = None,
        *args: Any,
        **kwargs: Any,
    ) -> None: ...
    def _iter(self, url: str, *args: Any, **kwargs: Any) -> Iterator[Any]: ...
    def read(self, item: str | None = None, *args: Any, **kwargs: Any) -> Iterator[bytes]: ...

class ZipReader(BaseReader):
    _options: dict[str, str | int | bool | None]
    _regex: Pattern[str] | None

    def __init__(
        self,
        *args: Any,
        options: dict[str, str | int | bool | None] | None = None,
        regex: str | None = None,
        **kwargs: Any,
    ) -> None: ...
    def _iter(self, fp: ZipFile, *args: Any, **kwargs: Any) -> Iterator[Any]: ...
    def read(self, item: BytesIO | ZipFile | None = None, *args: Any, **kwargs: Any) -> Iterator[ZipExtFile]: ...

class JsonReader(BaseReader):
    def _iter(self, fp: TextIOWrapper, *args: Any, **kwargs: Any) -> Iterator[Any]: ...

class JsonLinesReader(BaseReader):
    def _iter(self, fp: TextIOWrapper, *args: Any, **kwargs: Any) -> Iterator[Any]: ...

class GzipReader(BaseReader):
    def _iter(self, fp: bytes | BufferedIOBase, *args: Any, **kwargs: Any) -> Iterator[Any]: ...

class CSVReader(BaseReader):
    csv_options: dict[str, Any]
    as_dict: bool

    def __init__(
        self, *args: Any, csv_options: dict[str, Any] | None = None, as_dict: bool = True, **kwargs: Any
    ) -> None: ...
    def _iter(self, fp: Iterable[str], *args: Any, **kwargs: Any) -> Iterator[Any]: ...

class XMLReader(BaseReader):
    root_element: str

    def __init__(self, root_element: str | None = None, *args: Any, **kwargs: Any) -> None: ...
    def _iter(self, fp: TextIOWrapper, *args: Any, **kwargs: Any) -> Iterator[Any]: ...

class OAIPMHReader(BaseReader):
    _base_url: str
    _metadata_prefix: str
    _set: str
    _until: str
    _from: str
    _verb: str

    def __init__(
        self,
        *args: Any,
        base_url: str | None = None,
        metadata_prefix: str | None = None,
        set: str | None = None,
        from_date: str | None = None,
        until_date: str | None = None,
        verb: str | None = None,
        **kwargs: Any,
    ) -> None: ...
    def _iter(self, scythe: Incomplete, *args: Any, **kwargs: Any) -> Iterator[Any]: ...
    def read(self, item: None = None, *args: Any, **kwargs: Any) -> Iterator[dict[str, Incomplete]]: ...

def xml_to_dict(tree: _Element) -> dict[str, bytes]: ...

class RDFReader(BaseReader):
    @property
    def skos_core(self) -> Namespace: ...
    def _iter(self, rdf_graph: Graph) -> Iterator[Any]: ...
    def read(self, item: bytes | None = None, *args: Any, **kwargs: Any) -> Iterator[dict[str, Graph | URIRef]]: ...

class SPARQLReader(BaseReader):
    _origin: str
    _query: str
    _client_params: dict[str, str]

    def __init__(
        self,
        origin: str,
        query: str,
        mode: str = "r",
        client_params: dict[str, str] | None = None,
        *args: Any,
        **kwargs: Any,
    ) -> None: ...
    def _iter(self, fp: Any, *args: Any, **kwargs: Any) -> Iterator[Any]: ...
    def read(
        self, item: bytes | str | IOBase | TarFile | ZipFile | None = None, *args: Any, **kwargs: Any
    ) -> Iterator[dict[str, dict[str, str]]]: ...
