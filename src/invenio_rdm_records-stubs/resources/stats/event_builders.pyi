# Written by rpte-stubs. Put changes into stubs.toml, not here. 66e2d1f60f59ebcc
from typing import Any

from _typeshed import Incomplete
from invenio_base import invenio_url_for as invenio_url_for
from invenio_files_rest.app import Flask
from invenio_stats.utils import get_user as get_user
from werkzeug.local import LocalProxy

def _is_file_preview_url(url: str | None, recid: str, filename: str) -> bool: ...
def file_download_event_builder(
    event: dict[str, bool | int | str | None], sender_app: Flask | LocalProxy, **kwargs: Any
) -> dict[str, int | str | None]: ...
def record_view_event_builder(
    event: dict[str, bool | int | str | None], sender_app: Incomplete, **kwargs: Any
) -> dict[str, str | None] | None: ...
def check_if_via_api(
    event: dict[str, int | str | None], sender_app: Incomplete, **kwargs: Any
) -> dict[str, bool | int | str | None]: ...
def drop_if_via_api(
    event: dict[str, bool | str | None], sender_app: Incomplete, **kwargs: Any
) -> dict[str, bool | str | None] | None: ...
def build_record_unique_id(event: dict[str, bool | str | None]) -> dict[str, bool | str | None]: ...
