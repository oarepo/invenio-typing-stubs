# Written by rpte-stubs. Put changes into stubs.toml, not here. cf3f71eb8457e35d
from flask.app import Flask
from flask.blueprints import Blueprint as _Blueprint
from invenio_requests.services.files.errors import RequestFileNotFoundError as RequestFileNotFoundError

from .requests import read_file as read_file

def not_found_error(_: RequestFileNotFoundError) -> tuple[str, int]: ...
def create_ui_blueprint(app: Flask) -> _Blueprint: ...
