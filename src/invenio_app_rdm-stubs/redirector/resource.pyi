# Written by rpte-stubs. Put changes into stubs.toml, not here. d1c32743a9201fb2
from collections.abc import Callable
from typing import Any

from flask.wrappers import Response
from flask_resources import Resource, ResourceConfig
from invenio_records_resources.services.base.config import ConfiguratorMixin, FromConfig

type _JSON = dict[str, Any]

class RedirectorResource(Resource):
    rules: dict[str, dict[str, Callable[[], str | tuple[str, int]] | str]]
    config: RedirectorConfig  # type: ignore

    def __init__(self, config: RedirectorConfig) -> None: ...
    def create_url_rules(self) -> list[_JSON]: ...
    def redirect_view_factory(self) -> Response: ...

class RedirectorConfig(ResourceConfig, ConfiguratorMixin):
    blueprint_name: str
    rules: FromConfig
