# Written by rpte-stubs. Put changes into stubs.toml, not here. 695a3f6038055449
from invenio_app_rdm.records_ui.views.records import PreviewFile as _PreviewFile
from invenio_previewer.api import PreviewFile

from ..proxies import current_previewer as current_previewer

previewable_extensions: list[str]

def can_preview(file: PreviewFile | _PreviewFile) -> bool: ...
def preview(file: PreviewFile | _PreviewFile) -> str: ...
