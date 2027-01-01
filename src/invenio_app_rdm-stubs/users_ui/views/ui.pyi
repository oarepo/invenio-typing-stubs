# Written by rpte-stubs. Put changes into stubs.toml, not here. 4490cc693ae8076f
from flask.app import Flask
from flask.blueprints import Blueprint as _Blueprint
from flask.wrappers import Response
from flask_principal import PermissionDenied

from ..searchapp import search_app_context as search_app_context
from .dashboard import communities as communities, requests as requests, uploads as uploads

def not_found_error(error: Exception) -> tuple[str, int]: ...
def record_permission_denied_error(error: PermissionDenied) -> Response | tuple[str, int]: ...
def create_ui_blueprint(app: Flask) -> _Blueprint: ...
