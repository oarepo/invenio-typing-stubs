# Written by rpte-stubs. Put changes into stubs.toml, not here. 006a9030362d9b64
from invenio_app_rdm.records_ui.views.records import PreviewFile as _PreviewFile
from invenio_db.utils import read_only_session as read_only_session
from invenio_previewer.api import PreviewFile
from mistune.markdown import Markdown

from ..proxies import current_previewer as current_previewer
from ..utils import detect_encoding as detect_encoding

previewable_extensions: list[str]
markdown: Markdown

def render(file: PreviewFile | _PreviewFile) -> str: ...
def can_preview(file: PreviewFile | _PreviewFile) -> bool: ...
def preview(file: PreviewFile | _PreviewFile) -> str: ...
