# Written by rpte-stubs. Put changes into stubs.toml, not here. 6ca09125a92477f1
from _io import BytesIO, TextIOWrapper
from abc import ABC, abstractmethod
from collections.abc import Generator, Iterable
from gzip import GzipFile
from io import BufferedIOBase, IOBase
from re import Pattern
from tarfile import ExFileObject, TarFile
from typing import Any, Never
from zipfile import ZipExtFile, ZipFile

from _typeshed import Incomplete
from lxml.etree import _Element
from rdflib.graph import Graph
from rdflib.namespace import Namespace
from rdflib.term import URIRef

class BaseReader(ABC):
    _origin: str | None
    _mode: str

    def __init__(self, origin: str | None = None, mode: str = "r", *args: Any, **kwargs: Any) -> None: ...
    @abstractmethod
    def _iter(
        self, fp: Incomplete, *args: Any, **kwargs: Any
    ) -> Generator[bytes | BufferedIOBase | dict[str, Any] | list[str], None, None]: ...
    def read(
        self, item: bytes | str | IOBase | TarFile | ZipFile | None = None, *args: Any, **kwargs: Any
    ) -> Generator[dict[str, Any], None, None]: ...

class YamlReader(BaseReader):
    def _iter(self, fp: TextIOWrapper, *args: Any, **kwargs: Any) -> Generator[dict[str, str], None, None]: ...

class TarReader(BaseReader):
    _regex: Pattern

    def __init__(self, *args: Any, mode: str = "r|gz", regex: str | None = None, **kwargs: Any) -> None: ...
    def _iter(self, fp: TarFile, *args: Any, **kwargs: Any) -> Generator[ExFileObject, None, None]: ...
    def read(
        self, item: BytesIO | TarFile | None = None, *args: Any, **kwargs: Any
    ) -> Generator[ExFileObject, None, None]: ...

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
    def _iter(self, url: str, *args: Any, **kwargs: Any) -> Generator[bytes, None, None]: ...
    def read(self, item: str | None = None, *args: Any, **kwargs: Any) -> Generator[bytes, None, None]: ...

class ZipReader(BaseReader):
    _options: dict[str, str | int | bool | None]
    _regex: Pattern

    def __init__(
        self,
        *args: Any,
        options: dict[str, str | int | bool | None] | None = None,
        regex: str | None = None,
        **kwargs: Any,
    ) -> None: ...
    def _iter(self, fp: ZipFile, *args: Any, **kwargs: Any) -> Generator[ZipExtFile, None, None]: ...
    def read(
        self, item: BytesIO | ZipFile | None = None, *args: Any, **kwargs: Any
    ) -> Generator[ZipExtFile, None, None]: ...

class JsonReader(BaseReader):
    def _iter(self, fp: TextIOWrapper, *args: Any, **kwargs: Any) -> Generator[dict[str, Any], None, None]: ...

class JsonLinesReader(BaseReader):
    def _iter(self, fp: TextIOWrapper, *args: Any, **kwargs: Any) -> Generator[dict[str, Any], None, None]: ...

class GzipReader(BaseReader):
    def _iter(self, fp: bytes | BufferedIOBase, *args: Any, **kwargs: Any) -> Generator[GzipFile, None, None]: ...

class CSVReader(BaseReader):
    csv_options: dict[str, Any]
    as_dict: bool

    def __init__(
        self, *args: Any, csv_options: dict[str, Any] | None = None, as_dict: bool = True, **kwargs: Any
    ) -> None: ...
    def _iter(
        self, fp: Iterable[str], *args: Any, **kwargs: Any
    ) -> Generator[dict[str, Any] | list[str], None, None]: ...

class XMLReader(BaseReader):
    root_element: str

    def __init__(self, root_element: str | None = None, *args: Any, **kwargs: Any) -> None: ...
    def _iter(
        self, fp: TextIOWrapper, *args: Any, **kwargs: Any
    ) -> Generator[dict[str, dict[str, Any]], None, None]: ...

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
    def _iter(self, scythe: Incomplete, *args: Any, **kwargs: Any) -> Generator[dict[str, Incomplete], None, None]: ...
    def read(self, item: None = None, *args: Any, **kwargs: Any) -> Generator[dict[str, Incomplete], None, None]: ...

def xml_to_dict(tree: _Element) -> dict[str, bytes]: ...

class RDFReader(BaseReader):
    @property
    def skos_core(self) -> Namespace: ...
    def _iter(self, rdf_graph: Graph) -> Generator[dict[str, Graph | URIRef], None, None]: ...
    def read(
        self, item: bytes | None = None, *args: Any, **kwargs: Any
    ) -> Generator[dict[str, Graph | URIRef], None, None]: ...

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
    def _iter(self, fp: bytes | str | IOBase | TarFile | ZipFile, *args: Any, **kwargs: Any) -> Never: ...
    def read(
        self, item: bytes | str | IOBase | TarFile | ZipFile | None = None, *args: Any, **kwargs: Any
    ) -> Generator[dict[str, dict[str, str]], None, None]: ...
