# Written by rpte-stubs. Put changes into stubs.toml, not here. 4ae0ad5ea64a5356
from _io import BufferedReader
from collections.abc import Iterator, ValuesView
from contextlib import _GeneratorContextManager
from functools import cached_property
from typing import Any

from flask.wrappers import Response as _Response
from flask_principal import Identity
from invenio_records_resources.records.api import FileRecord, Record
from invenio_records_resources.services.base.links import LinksTemplate
from invenio_records_resources.services.files.extractors.zip import ZipFileProxy
from invenio_records_resources.services.files.service import FileService

from ...proxies import current_transfer_registry as current_transfer_registry
from ..base import ServiceItemResult as ServiceItemResult, ServiceListResult as ServiceListResult
from ..records.results import RecordItem as RecordItem

type _JSON = dict[str, Any]

class FileItem(RecordItem):
    _file: FileRecord
    _record: Any

    def __init__(
        self,
        service: FileService,
        identity: Identity,
        file_: FileRecord,
        record: Record,
        errors: list[str] | None = None,
        links_tpl: LinksTemplate | None = None,
    ) -> None: ...
    @property
    def file_id(self) -> str: ...
    @property
    def _obj(self) -> FileRecord: ...
    @property
    def links(self) -> dict[str, Any]: ...
    def send_file(self, restricted: bool = True, as_attachment: bool = False) -> _Response: ...
    def open_stream(self, mode: str) -> _GeneratorContextManager: ...
    def get_stream(self, mode: str) -> BufferedReader: ...

class FileList(ServiceListResult):
    _identity: Identity
    _record: Record
    _results: ValuesView | list[FileRecord]
    _service: FileService
    _links_tpl: LinksTemplate
    _links_item_tpl: LinksTemplate

    def __init__(
        self,
        service: FileService,
        identity: Identity,
        results: ValuesView | list[FileRecord],
        record: Record,
        links_tpl: LinksTemplate | None = None,
        links_item_tpl: LinksTemplate | None = None,
    ) -> None: ...
    @property
    def entries(self) -> Iterator[dict[str, Any]]: ...
    def to_dict(self) -> _JSON: ...

class ContainerListResult(ServiceListResult):
    _service: FileService
    _identity: Identity
    _listing: dict[str, Any]
    _item_template: LinksTemplate

    def __init__(
        self,
        service: FileService,
        identity: Identity,
        listing: dict[str, Any],
        item_template: LinksTemplate | None = None,
    ) -> None: ...
    def _expand_links(self, container_item_metadata: dict[str, int | str]) -> None: ...
    @cached_property
    def entries(self) -> Iterator[dict[str, Any]]: ...
    @cached_property
    def directories(self) -> Iterator[dict[str, Any]]: ...
    def to_dict(self) -> _JSON: ...

class ContainerItemResult(ServiceItemResult):
    _service: FileService
    _identity: Identity
    _extracted_stream: ZipFileProxy
    _extracted_path: str
    size: int
    mimetype: str
    _record: Record
    _file_record: FileRecord

    def __init__(
        self,
        service: FileService,
        identity: Identity,
        record: Record,
        file_record: FileRecord,
        extracted_stream: ZipFileProxy,
        extracted_path: str,
        size: int | None = None,
        mimetype: str | None = None,
    ) -> None: ...
    @property
    def file_id(self) -> str: ...
    def send_file(self, restricted: bool = True, as_attachment: bool = False) -> _Response: ...
