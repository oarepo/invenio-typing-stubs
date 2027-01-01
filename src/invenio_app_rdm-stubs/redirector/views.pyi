# Written by rpte-stubs. Put changes into stubs.toml, not here. abd7443b0329a6b6
from flask.app import Flask
from flask.blueprints import Blueprint

from .resource import RedirectorConfig as RedirectorConfig, RedirectorResource as RedirectorResource

def create_blueprint(app: Flask) -> Blueprint: ...
