# Written by rpte-stubs. Put changes into stubs.toml, not here. 8d4f15492f117f8a
from invenio_app_rdm.records_ui.views.records import PreviewFile as _PreviewFile
from invenio_previewer.api import PreviewFile
from mistune.markdown import Markdown

previewable_extensions: list[str]
markdown: Markdown

def render(file: PreviewFile | _PreviewFile) -> str: ...
def can_preview(file: PreviewFile | _PreviewFile) -> bool: ...
def preview(file: PreviewFile | _PreviewFile) -> str: ...
