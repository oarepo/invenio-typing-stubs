# Written by rpte-stubs. Put changes into stubs.toml, not here. 26571279a5038802
from invenio_app_rdm.records_ui.views.records import PreviewFile as _PreviewFile
from invenio_previewer.api import PreviewFile

previewable_extensions: list[str]

def can_preview(file: PreviewFile | _PreviewFile) -> bool: ...
def preview(file: PreviewFile | _PreviewFile) -> str: ...
