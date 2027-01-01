# Written by rpte-stubs. Put changes into stubs.toml, not here. 110550b2ba33802e
from flask.blueprints import Blueprint as _Blueprint

from .api import create_request_events_bp, create_request_files_bp, create_requests_bp
from .ui import create_ui_blueprint

blueprint: _Blueprint

__all__ = (
    "blueprint",
    "create_ui_blueprint",
    "create_requests_bp",
    "create_request_events_bp",
    "create_request_files_bp",
)
