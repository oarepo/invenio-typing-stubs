# Written by rpte-stubs. Put changes into stubs.toml, not here. 6f491fadb7713e90
from _io import BufferedReader
from typing import Any

from _typeshed import Incomplete
from flask.wrappers import Response
from invenio_communities.communities.services.results import CommunityItem
from invenio_drafts_resources.resources.records.errors import DraftNotCreatedError
from invenio_pidstore.errors import PIDDoesNotExistError
from invenio_rdm_records.services.errors import RecordDeletedException
from invenio_records_resources.services.errors import RecordPermissionDeniedError
from invenio_records_resources.services.files.extractors.zip import ZipFileProxy
from invenio_records_resources.services.files.results import ContainerItemResult, FileItem, FileList
from invenio_records_resources.services.records.results import RecordItem

def get_record_community(record: dict[str, Any]) -> tuple[CommunityItem | None, str | None]: ...
def get_default_record_citation(record_ui: dict[str, Any]) -> str: ...

class PreviewFile:
    file: FileItem
    data: dict[str, Any]
    record: RecordItem
    size: int
    filename: str
    bucket: str
    uri: str
    is_iframe: bool

    def __init__(
        self,
        file_item: FileItem,
        record_pid_value: str,
        record: RecordItem | None = None,
        url: str | None = None,
        is_iframe: bool = False,
    ) -> None: ...
    def is_local(self) -> bool: ...
    def has_extensions(self, *exts: str) -> bool: ...
    def open(self) -> BufferedReader: ...

class PreviewContainerItem(PreviewFile):
    path: str
    size: int
    container_item_filename: str
    uri: str

    def __init__(
        self,
        file_item: FileItem,
        record_pid_value: str,
        path: str,
        extracted_file_size: int,
        record: RecordItem | None = None,
        url: str | None = None,
        is_iframe: bool = False,
    ) -> None: ...
    def has_extensions(self, *exts: str) -> bool: ...
    def open(self) -> ZipFileProxy: ...

def record_detail(
    pid_value: str,
    record: RecordItem,
    files: FileList | None,
    media_files: FileList,
    is_preview: bool = False,
    include_deleted: bool = False,
    preview_file: str | None = None,
) -> str: ...
def record_export(
    pid_value: str,
    record: RecordItem,
    export_format: str | None = None,
    permissions: dict[str, bool] | None = None,
    is_preview: bool = False,
) -> tuple[str, int, dict[str, str]]: ...
def record_file_preview(
    pid_value: str,
    record: RecordItem | None = None,
    pid_type: str = "recid",
    file_metadata: FileItem | None = None,
    is_preview: bool = False,
    include_deleted: bool = False,
    is_iframe: bool = False,
    **kwargs: Any,
) -> str: ...
def record_container_item_preview(
    pid_value: str, record: RecordItem | None = None, file_metadata: FileItem | None = None, **kwargs: Any
) -> str: ...
def find_container_item(container_item_metadata: Incomplete, path_parts: Incomplete) -> Incomplete | None: ...
def record_file_download(
    pid_value: str, file_item: FileItem | None = None, is_preview: bool = False, **kwargs: Any
) -> Response: ...
def record_container_item_download(
    pid_value: str, container_item: ContainerItemResult | None = None, is_preview: bool = False, **kwargs: Any
) -> Response: ...
def record_thumbnail(pid_value: str, size: int, record: RecordItem | None = None, **kwargs: Any) -> Response: ...
def record_media_file_download(
    pid_value: str, file_item: FileItem | None = None, is_preview: bool = False, **kwargs: Any
) -> Response: ...
def record_latest(record: RecordItem | None = None, **kwargs: Any) -> Response: ...
def record_from_pid(record: RecordItem | None = None, **kwargs: Any) -> Response: ...
def not_found_error(error: PIDDoesNotExistError) -> tuple[str, int]: ...
def draft_not_found_error(error: DraftNotCreatedError) -> tuple[str, int]: ...
def record_tombstone_error(error: RecordDeletedException) -> tuple[str, int]: ...
def record_permission_denied_error(error: RecordPermissionDeniedError) -> Response | tuple[str, int]: ...
