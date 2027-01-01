# Written by rpte-stubs. Put changes into stubs.toml, not here. 37a14904261de85c
from typing import Any

from invenio_records_resources.resources.records.resource import request_view_args
from marshmallow.fields import String

from .names import record_type

type _JSON = dict[str, Any]

class NamesResourceConfig(record_type.resource_config_cls):
    routes: dict[str, str]
    request_view_args: dict[str, String]

class NamesResource(record_type.resource_cls):
    def create_url_rules(self) -> list[_JSON]: ...
    def name_resolve_by_id(self) -> tuple[dict[str, Any], int]: ...
