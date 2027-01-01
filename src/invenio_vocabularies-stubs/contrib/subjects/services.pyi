# Written by rpte-stubs. Put changes into stubs.toml, not here. aa4df44bd5c9c1c3
from flask_principal import Identity
from invenio_records_resources.services.records.config import RecordServiceConfig

from ...records.models import VocabularyScheme
from .subjects import record_type

SubjectsServiceConfig: type[RecordServiceConfig]

class SubjectsService(record_type.service_cls):
    def create_scheme(self, identity: Identity, id_: str, name: str = "", uri: str = "") -> VocabularyScheme: ...
