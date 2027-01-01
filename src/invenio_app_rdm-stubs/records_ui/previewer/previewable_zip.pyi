# Written by rpte-stubs. Put changes into stubs.toml, not here. 0d2841d7985c7eec
from typing import Any

from invenio_access.permissions import system_identity as system_identity
from invenio_app_rdm.records_ui.views.records import PreviewFile
from invenio_base import invenio_url_for as invenio_url_for
from invenio_i18n import lazy_gettext as _
from invenio_previewer.proxies import current_previewer as current_previewer
from invenio_previewer.views import is_container_item_previewable as is_container_item_previewable
from invenio_rdm_records.proxies import current_rdm_records_service as current_rdm_records_service
from invenio_records_resources.services.errors import InvalidFileContentError as InvalidFileContentError

from ..views.records import PreviewContainerItem as PreviewContainerItem

previewable_extensions: list[str]

def create_container_item_preview_link(record_id: str, container_filename: str, item_path: str) -> str: ...
def convert_zip_list_container(
    entries: list[dict[str, Any]], directories: list[dict[str, Any]], record_id: str, container_filename: str
) -> dict[str, Any]: ...
def can_preview(file: PreviewFile) -> bool: ...
def preview(file: PreviewFile) -> str: ...
