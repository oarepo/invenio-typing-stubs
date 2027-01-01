# Written by rpte-stubs. Put changes into stubs.toml, not here. 18f5f3cd268ef334
from flask.app import Flask
from flask.blueprints import Blueprint as _Blueprint
from invenio_requests.services.files.errors import RequestFileNotFoundError

def not_found_error(_: RequestFileNotFoundError) -> tuple[str, int]: ...
def create_ui_blueprint(app: Flask) -> _Blueprint: ...
