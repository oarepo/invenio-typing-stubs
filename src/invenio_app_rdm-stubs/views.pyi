# Written by rpte-stubs. Put changes into stubs.toml, not here. dc737bda4aa5a9bc
from collections.abc import Callable
from typing import Any

from flask.app import Flask
from flask.blueprints import Blueprint
from flask.typing import ResponseReturnValue

type _JSON = dict[str, Any]

def create_url_rule(rule: str, default_view_func: Callable[..., ResponseReturnValue]) -> _JSON: ...
def create_administration_moderation_requests_bp(app: Flask) -> Blueprint: ...
