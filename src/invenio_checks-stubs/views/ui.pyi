# Written by rpte-stubs. Put changes into stubs.toml, not here. 32295f0b332524e6
from flask.app import Flask
from flask.blueprints import Blueprint as _Blueprint

def create_ui_blueprint(app: Flask) -> _Blueprint: ...
