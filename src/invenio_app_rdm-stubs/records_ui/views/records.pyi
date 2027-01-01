# Written by rpte-stubs. Put changes into stubs.toml, not here. 449b85c51a3a4956
from _io import BufferedReader
from typing import Any

from _typeshed import Incomplete
from flask.wrappers import Response
from flask_principal import AnonymousIdentity as AnonymousIdentity
from invenio_app_rdm.records_ui.previewer.iiif_simple import previewable_extensions as image_extensions
from invenio_base.utils import obj_or_import_string as obj_or_import_string
from invenio_communities.communities.resources.serializer import UICommunityJSONSerializer as UICommunityJSONSerializer
from invenio_communities.communities.services.results import CommunityItem
from invenio_communities.errors import CommunityDeletedError as CommunityDeletedError
from invenio_communities.proxies import current_communities as current_communities
from invenio_communities.views.communities import render_community_theme_template as render_community_theme_template
from invenio_drafts_resources.resources.records.errors import DraftNotCreatedError
from invenio_i18n.proxies import current_i18n as current_i18n
from invenio_previewer.extensions import default as default_previewer
from invenio_previewer.proxies import current_previewer as current_previewer
from invenio_rdm_records.proxies import current_rdm_records as current_rdm_records
from invenio_rdm_records.records.systemfields.access.access_settings import AccessSettings as AccessSettings
from invenio_rdm_records.requests import (
    CommunityInclusion as CommunityInclusion,
    CommunitySubmission as CommunitySubmission,
)
from invenio_rdm_records.resources.serializers import (
    StringCitationSerializer as StringCitationSerializer,
    UIJSONSerializer as UIJSONSerializer,
)
from invenio_rdm_records.services.errors import RecordDeletedException
from invenio_records_resources.services.errors import RecordPermissionDeniedError
from invenio_records_resources.services.files.extractors.zip import ZipFileProxy
from invenio_records_resources.services.files.results import ContainerItemResult, FileItem, FileList
from invenio_records_resources.services.records.results import RecordItem
from invenio_requests.proxies import current_requests_service as current_requests_service
from invenio_search.api import dsl as dsl
from invenio_stats.proxies import current_stats as current_stats
from invenio_users_resources.proxies import current_user_resources as current_user_resources

from ..utils import (
    evaluate_record_deletion as evaluate_record_deletion,
    get_external_resources as get_external_resources,
)
from .decorators import (
    add_signposting_content_resources as add_signposting_content_resources,
    add_signposting_landing_page as add_signposting_landing_page,
    add_signposting_metadata_resources as add_signposting_metadata_resources,
    pass_container_item as pass_container_item,
    pass_file_item as pass_file_item,
    pass_file_metadata as pass_file_metadata,
    pass_include_deleted as pass_include_deleted,
    pass_is_iframe as pass_is_iframe,
    pass_is_preview as pass_is_preview,
    pass_preview_file as pass_preview_file,
    pass_record_files as pass_record_files,
    pass_record_from_pid as pass_record_from_pid,
    pass_record_latest as pass_record_latest,
    pass_record_media_files as pass_record_media_files,
    pass_record_or_draft as pass_record_or_draft,
)
from .deposits import (
    VocabulariesOptions as VocabulariesOptions,
    get_user_communities_memberships as get_user_communities_memberships,
    load_custom_fields as load_custom_fields,
)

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
def not_found_error(error: Exception) -> tuple[str, int]: ...
def draft_not_found_error(error: DraftNotCreatedError) -> tuple[str, int]: ...
def record_tombstone_error(error: RecordDeletedException) -> tuple[str, int]: ...
def record_permission_denied_error(error: RecordPermissionDeniedError) -> Response | tuple[str, int]: ...
