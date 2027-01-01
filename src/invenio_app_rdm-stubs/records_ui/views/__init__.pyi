# Written by rpte-stubs. Put changes into stubs.toml, not here. cb8b5a8b9f1c3414
from flask.app import Flask
from flask.blueprints import Blueprint as _Blueprint
from invenio_app_rdm.views import create_url_rule as create_url_rule
from invenio_drafts_resources.resources.records.errors import DraftNotCreatedError as DraftNotCreatedError
from invenio_pidstore.errors import (
    PIDDeletedError as PIDDeletedError,
    PIDDoesNotExistError as PIDDoesNotExistError,
    PIDUnregistered as PIDUnregistered,
)
from invenio_rdm_records.services.errors import RecordDeletedException as RecordDeletedException
from invenio_records_resources.services.errors import (
    FileKeyNotFoundError as FileKeyNotFoundError,
    PermissionDeniedError as PermissionDeniedError,
    RecordPermissionDeniedError as RecordPermissionDeniedError,
)

from ..searchapp import search_app_context as search_app_context
from .deposits import (
    community_upload as community_upload,
    deposit_create as deposit_create,
    deposit_edit as deposit_edit,
)
from .filters import (
    can_list_files as can_list_files,
    compact_number as compact_number,
    custom_fields_search as custom_fields_search,
    get_scheme_label as get_scheme_label,
    has_images as has_images,
    has_previewable_files as has_previewable_files,
    localize_number as localize_number,
    make_files_preview_compatible as make_files_preview_compatible,
    namespace_url as namespace_url,
    order_entries as order_entries,
    pid_url as pid_url,
    select_preview_file as select_preview_file,
    to_previewer_files as to_previewer_files,
    transform_record as transform_record,
    truncate_number as truncate_number,
)
from .records import (
    draft_not_found_error as draft_not_found_error,
    not_found_error as not_found_error,
    record_container_item_download as record_container_item_download,
    record_container_item_preview as record_container_item_preview,
    record_detail as record_detail,
    record_export as record_export,
    record_file_download as record_file_download,
    record_file_preview as record_file_preview,
    record_from_pid as record_from_pid,
    record_latest as record_latest,
    record_media_file_download as record_media_file_download,
    record_permission_denied_error as record_permission_denied_error,
    record_thumbnail as record_thumbnail,
    record_tombstone_error as record_tombstone_error,
)

def create_blueprint(app: Flask) -> _Blueprint: ...
