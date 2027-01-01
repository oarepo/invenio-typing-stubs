# Written by rpte-stubs. Put changes into stubs.toml, not here. 3f5ae6be756f9478
from invenio_jsonschemas.ext import InvenioJSONSchemasState
from werkzeug.local import LocalProxy

current_jsonschemas: InvenioJSONSchemasState
current_refresolver_store: LocalProxy
