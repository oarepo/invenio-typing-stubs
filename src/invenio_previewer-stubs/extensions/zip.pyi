# Written by rpte-stubs. Put changes into stubs.toml, not here. 031cac737b4297d8
from _io import _BufferedIOBase
from typing import Any
from zipfile import ZipFile

from invenio_app_rdm.records_ui.views.records import PreviewFile as _PreviewFile
from invenio_db.utils import read_only_session as read_only_session
from invenio_i18n import gettext as _
from invenio_previewer.api import PreviewFile

from ..proxies import current_previewer as current_previewer

previewable_extensions: list[str]

def _open_zip(fp: _BufferedIOBase, max_files_count: int) -> ZipFile: ...
def make_tree(file: PreviewFile | _PreviewFile) -> tuple[dict[str, Any], bool, str | None]: ...
def children_to_list(node: dict[str, Any]) -> dict[str, int | map | str]: ...
def can_preview(file: PreviewFile | _PreviewFile) -> bool: ...
def preview(file: PreviewFile | _PreviewFile) -> str: ...
