# Written by rpte-stubs. Put changes into stubs.toml, not here. d906070bd445571a
from flask_principal import Identity
from invenio_records_resources.services.records.config import RecordServiceConfig
from invenio_records_resources.services.records.results import RecordItem

from .names import record_type

NamesServiceConfig: type[RecordServiceConfig]

class NamesService(record_type.service_cls):
    def resolve(self, identity: Identity, id_: str, id_type: str, many: bool = False) -> RecordItem: ...
