# Written by rpte-stubs. Put changes into stubs.toml, not here. fdae766576f4062e
from flask import Flask as FlaskBase

from .wrappers import Request

class Flask(FlaskBase):
    request_class: type[Request]
