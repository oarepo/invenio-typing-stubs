# Written by rpte-stubs. Put changes into stubs.toml, not here. d41269995d40dd63
from invenio_app_rdm.records_ui.views.records import PreviewFile as _PreviewFile
from invenio_previewer.api import PreviewFile
from nbconvert.exporters.exporter import ResourcesDict

previewable_extensions: list[str]
NBCONVERT_THEME_LAB_EXTRA_CSS: list[str]

def render(file: PreviewFile | _PreviewFile) -> tuple[str, ResourcesDict]: ...
def can_preview(file: PreviewFile | _PreviewFile) -> bool: ...
def preview(file: PreviewFile | _PreviewFile) -> str: ...
