# Written by rpte-stubs. Put changes into stubs.toml, not here. a49804f3b7957b34
from collections.abc import Callable, Iterable, Iterator
from io import IOBase
from pathlib import Path
from tarfile import ExFileObject, TarFile
from typing import Any
from zipfile import ZipFile

from flask.app import Flask
from invenio_access.permissions import system_identity as system_identity
from invenio_vocabularies.contrib.names.s3client import S3OrcidClient as S3OrcidClient
from invenio_vocabularies.datastreams.datastreams import StreamEntry
from werkzeug.utils import cached_property

from ...datastreams.errors import TransformerError as TransformerError
from ...datastreams.readers import BaseReader as BaseReader, SimpleHTTPReader as SimpleHTTPReader
from ...datastreams.transformers import BaseTransformer as BaseTransformer
from ...datastreams.writers import ServiceWriter as ServiceWriter

class OrcidDataSyncReader(BaseReader):
    s3_client: S3OrcidClient
    since: str | None

    def __init__(
        self, origin: str | None = None, mode: str = "r", since: str | None = None, *args: Any, **kwargs: Any
    ) -> None: ...
    def _fetch_orcid_data(self, app: Flask, orcid_to_sync: str, bucket: str) -> bytes | None: ...
    def _process_lambda_file(self, fileobj: ExFileObject) -> Iterator[str]: ...
    def _iter(self, orcids: Iterable[str]) -> Iterator[bytes]: ...
    def read(
        self, item: bytes | str | IOBase | TarFile | ZipFile | None = None, *args: Any, **kwargs: Any
    ) -> Iterator[bytes]: ...
    def _chunked_iter(self, iterable: Iterable[str], batch_size: int) -> Iterator[list[str]]: ...

class OrcidHTTPReader(SimpleHTTPReader):
    def __init__(self, *args: Any, test_mode: bool = True, **kwargs: Any) -> None: ...

DEFAULT_NAMES_EXCLUDE_REGEX: str

class OrcidOrgToAffiliationMapper:
    _org_ids_mapping_file: str | Path | None

    def __init__(
        self, org_ids_mapping: dict[tuple[str, str], str] | None = None, org_ids_mapping_file: str | Path | None = None
    ) -> None: ...
    @cached_property
    def org_ids_mapping(self) -> dict[tuple[str, str], str]: ...
    def __call__(self, org_scheme: str, org_id: str) -> str: ...

class OrcidTransformer(BaseTransformer):
    _names_exclude_regex: str
    _org_id_to_affiliation_id_func: OrcidOrgToAffiliationMapper

    def __init__(
        self,
        *args: Any,
        names_exclude_regex: str = ...,
        org_id_to_affiliation_id_func: Callable[[str, str], str] | None = None,
        **kwargs: Any,
    ) -> None: ...
    def org_id_to_affiliation_id(self, org_scheme: str, org_id: str) -> str: ...
    def apply(self, stream_entry: StreamEntry, **kwargs: Any) -> StreamEntry: ...
    def _is_valid_name(self, name: str) -> bool: ...
    def _extract_affiliations(self, record: dict[str, dict[str, Any]]) -> list[dict[str, str]]: ...
    def _extract_affiliation_id(self, org: dict[str, Any]) -> str: ...

class NamesServiceWriter(ServiceWriter):
    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
    def _entry_id(self, entry: dict[str, Any]) -> str: ...

VOCABULARIES_DATASTREAM_READERS: dict[str, type[OrcidDataSyncReader | OrcidHTTPReader]]
VOCABULARIES_DATASTREAM_TRANSFORMERS: dict[str, type[OrcidTransformer]]
VOCABULARIES_DATASTREAM_WRITERS: dict[str, type[NamesServiceWriter]]
DATASTREAM_CONFIG: dict[str, list[dict[str, Any]]]
ORCID_PRESET_DATASTREAM_CONFIG: dict[str, Any]
