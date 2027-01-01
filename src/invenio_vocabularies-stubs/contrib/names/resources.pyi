# Written by rpte-stubs. Put changes into stubs.toml, not here. 74ebc71feaafbd5e
from collections.abc import Mapping
from typing import Any

from flask_resources import (
    resource_requestctx as resource_requestctx,
    response_handler as response_handler,
    route as route,
)
from invenio_records_resources.resources.records.resource import request_view_args as request_view_args
from marshmallow.fields import String

from .names import record_type as record_type

type _JSON = dict[str, Any]

class NamesResourceConfig(record_type.resource_config_cls):
    routes: Mapping[str, str]
    request_view_args: dict[str, String]

class NamesResource(record_type.resource_cls):
    def create_url_rules(self) -> list[_JSON]: ...
    def name_resolve_by_id(self) -> tuple[dict[str, Any], int]: ...
