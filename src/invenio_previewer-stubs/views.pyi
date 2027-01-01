# Written by rpte-stubs. Put changes into stubs.toml, not here. 81a95071f92a7676
from typing import Any

from flask.blueprints import Blueprint as _Blueprint
from invenio_pidstore.models import PersistentIdentifier
from invenio_records.api import Record

from .api import PreviewFile as PreviewFile
from .extensions import default as default
from .proxies import current_previewer as current_previewer

blueprint: _Blueprint

def preview(pid: PersistentIdentifier, record: Record, template: str | None = None, **kwargs: Any) -> str: ...
@blueprint.app_template_test("previewable")
def is_previewable(extension: str) -> bool: ...
@blueprint.app_template_test("container_item_previewable")
def is_container_item_previewable(extension: str) -> bool: ...
