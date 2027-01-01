# Written by rpte-stubs. Put changes into stubs.toml, not here. 6155b7e8b6f0b9ae
from invenio_app_rdm.records_ui.views.records import PreviewFile as _PreviewFile
from invenio_previewer.api import PreviewFile

previewable_extensions: list[str]
max_bytes: int

def render(file: PreviewFile | _PreviewFile) -> str: ...
def can_preview(file: PreviewFile | _PreviewFile) -> bool: ...
def preview(file: PreviewFile | _PreviewFile) -> str: ...
