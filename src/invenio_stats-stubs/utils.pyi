# Written by rpte-stubs. Put changes into stubs.toml, not here. 5781422b03b3ccfe
from datetime import datetime
from typing import Any

from _typeshed import Incomplete
from flask_login import current_user as current_user
from flask_principal import Permission
from invenio_cache import current_cache as current_cache
from invenio_search.engine import dsl as dsl

type _JSON = dict[str, Any]

def format_datetime_iso(dt: datetime, replace_microsecond: bool = False) -> str: ...
def get_anonymization_salt(ts: datetime) -> str: ...
def get_bucket_size(
    client: Incomplete, index: str, agg_field: str, start_date: str | None = None, end_date: str | None = None
) -> int: ...
def get_user() -> dict[str, str | None]: ...

AllowAllPermission: Permission

def default_permission_factory(query_name: str, params: _JSON) -> Permission | None: ...
