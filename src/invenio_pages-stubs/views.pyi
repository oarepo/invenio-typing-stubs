# Written by rpte-stubs. Put changes into stubs.toml, not here. 5b07db8f8612e0dc
from collections.abc import Awaitable, Callable
from typing import Any

from flask.app import Flask
from flask.blueprints import Blueprint as _Blueprint
from flask.typing import ResponseReturnValue
from flask.wrappers import Response
from werkzeug.exceptions import NotFound

blueprint: _Blueprint

@blueprint.app_template_filter("render_string")
def render_string(source: str) -> str: ...
def handle_not_found(
    exception: NotFound, **extra: Callable[[NotFound], ResponseReturnValue | Awaitable[ResponseReturnValue]]
) -> Response: ...
def add_url_rule(url: str, app: Flask | None = None) -> None: ...
def create_pages_api_bp(app: Flask) -> _Blueprint: ...
def render_page(path: str, **template_ctx: Any) -> str: ...
def create_page_view(page_path: str) -> Callable[[], str]: ...
