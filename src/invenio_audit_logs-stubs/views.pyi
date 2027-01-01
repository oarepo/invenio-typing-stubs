# Written by rpte-stubs. Put changes into stubs.toml, not here. c36f4269ac94020d
from flask.app import Flask
from flask.blueprints import Blueprint as _Blueprint

blueprint: _Blueprint

def create_audit_logs_blueprint(app: Flask) -> _Blueprint: ...
