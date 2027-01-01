# Written by rpte-stubs. Put changes into stubs.toml, not here. b95b6b05e66d40d6
from flask_principal import Identity
from invenio_db import db as db
from invenio_records_resources.services.records.config import RecordServiceConfig

from ...records.models import VocabularyScheme as VocabularyScheme
from .subjects import record_type as record_type

SubjectsServiceConfig: type[RecordServiceConfig]

class SubjectsService(record_type.service_cls):
    def create_scheme(self, identity: Identity, id_: str, name: str = "", uri: str = "") -> VocabularyScheme: ...
