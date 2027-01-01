# Written by rpte-stubs. Put changes into stubs.toml, not here. 56f3b0992bdb40a0
from flask.blueprints import Blueprint as _Blueprint
from invenio_jsonschemas.ext import InvenioJSONSchemasState

from .errors import JSONSchemaNotFound as JSONSchemaNotFound

def create_blueprint(state: InvenioJSONSchemasState) -> _Blueprint: ...
