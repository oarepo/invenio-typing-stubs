# Written by rpte-stubs. Put changes into stubs.toml, not here. 4ca2fd878292bfa1
from flask.blueprints import Blueprint as _Blueprint
from invenio_jsonschemas.ext import InvenioJSONSchemasState

def create_blueprint(state: InvenioJSONSchemasState) -> _Blueprint: ...
