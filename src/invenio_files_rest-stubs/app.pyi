# Written by rpte-stubs. Put changes into stubs.toml, not here. bff7ba74c5f18982
from flask import Flask as FlaskBase

from .wrappers import Request as Request

class Flask(FlaskBase):
    request_class: type[Request]
