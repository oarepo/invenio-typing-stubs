# Written by rpte-stubs. Put changes into stubs.toml, not here. 309d2461c4414176
from typing import Any

from flask.blueprints import Blueprint as _Blueprint
from invenio_pidstore.models import PersistentIdentifier
from invenio_records.api import Record

blueprint: _Blueprint

def preview(pid: PersistentIdentifier, record: Record, template: str | None = None, **kwargs: Any) -> str: ...
@blueprint.app_template_test("previewable")
def is_previewable(extension: str) -> bool: ...
@blueprint.app_template_test("container_item_previewable")
def is_container_item_previewable(extension: str) -> bool: ...
