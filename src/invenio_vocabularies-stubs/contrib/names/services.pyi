# Written by rpte-stubs. Put changes into stubs.toml, not here. 5a4b2c14f5241f4f
from flask_principal import Identity
from invenio_pidstore.errors import PIDDoesNotExistError as PIDDoesNotExistError
from invenio_records_resources.services.records.config import RecordServiceConfig
from invenio_records_resources.services.records.results import RecordItem
from invenio_search.engine import dsl as dsl

from .names import record_type as record_type

NamesServiceConfig: type[RecordServiceConfig]

class NamesService(record_type.service_cls):
    def resolve(self, identity: Identity, id_: str, id_type: str, many: bool = False) -> RecordItem: ...
