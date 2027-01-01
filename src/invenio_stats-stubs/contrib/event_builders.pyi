# Written by rpte-stubs. Put changes into stubs.toml, not here. 41204ec134b1a3ff
from typing import Any

from flask.app import Flask
from flask_sqlalchemy.model import Model

from ..utils import format_datetime_iso as format_datetime_iso, get_user as get_user

def _build_timestamp() -> str: ...
def file_download_event_builder(
    event: dict[str, int | str | None], sender_app: Flask, obj: Model | None = None, **kwargs: Any
) -> dict[str, int | str | None]: ...
def build_file_unique_id(doc: dict[str, bool | int | str | None]) -> dict[str, bool | int | str | None]: ...
def build_record_unique_id(doc: dict[str, bool | int | str | None]) -> dict[str, bool | int | str | None]: ...
def record_view_event_builder(
    event: dict[str, str | None], sender_app: Flask, pid: Model | None = None, record: dict | None = None, **kwargs: Any
) -> dict[str, str | None]: ...
