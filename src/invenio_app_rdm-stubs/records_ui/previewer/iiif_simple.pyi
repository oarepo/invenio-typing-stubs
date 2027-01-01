# Written by rpte-stubs. Put changes into stubs.toml, not here. ceda8859d4dce72a
from invenio_app_rdm.records_ui.views.records import PreviewFile
from werkzeug.local import LocalProxy

previewable_extensions: LocalProxy
native_extensions: list[str]

def can_preview(file: PreviewFile) -> bool: ...
def preview(file: PreviewFile) -> str: ...
