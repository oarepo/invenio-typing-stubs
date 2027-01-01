# Written by rpte-stubs. Put changes into stubs.toml, not here. 1b10bb40b71e2bf8
from invenio_app_rdm.records_ui.views.records import PreviewFile as _PreviewFile
from invenio_db.utils import read_only_session as read_only_session
from invenio_i18n import gettext as _
from invenio_previewer.api import PreviewFile
from nbconvert.exporters.exporter import ResourcesDict

from ..proxies import current_previewer as current_previewer

previewable_extensions: list[str]
NBCONVERT_THEME_LAB_EXTRA_CSS: list[str]

def render(file: PreviewFile | _PreviewFile) -> tuple[str, ResourcesDict]: ...
def can_preview(file: PreviewFile | _PreviewFile) -> bool: ...
def preview(file: PreviewFile | _PreviewFile) -> str: ...
