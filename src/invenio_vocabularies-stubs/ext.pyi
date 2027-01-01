# Written by rpte-stubs. Put changes into stubs.toml, not here. ebfb219a2216b20b
from typing import type_check_only

from flask.app import Flask
from invenio_records_resources.resources.records.resource import RecordResource
from invenio_records_resources.services.records.config import RecordServiceConfig
from invenio_records_resources.services.records.service import RecordService

from .contrib.names import NamesResource, NamesService
from .contrib.subjects import SubjectsService
from .resources import VocabulariesAdminResource, VocabulariesResource
from .services.config import VocabularyTypesServiceConfig
from .services.service import VocabulariesService, VocabularyTypeService

@type_check_only
class _ServiceConfigs:
    affiliations: type[RecordServiceConfig]
    awards: type[RecordServiceConfig]
    funders: type[RecordServiceConfig]
    names: type[RecordServiceConfig]
    subjects: type[RecordServiceConfig]
    vocabulary_types: type[VocabularyTypesServiceConfig]

class InvenioVocabularies(object):
    resource: VocabulariesResource
    service: None
    affiliations_service: RecordService
    awards_service: RecordService
    funders_service: RecordService
    names_service: NamesService
    subjects_service: SubjectsService
    vocabularies_service: VocabulariesService
    vocabulary_types_service: VocabularyTypeService
    affiliations_resource: RecordResource
    funders_resource: RecordResource
    names_resource: NamesResource
    awards_resource: RecordResource
    subjects_resource: RecordResource
    vocabulary_admin_resource: VocabulariesAdminResource

    def __init__(self, app: Flask | None = None) -> None: ...
    def init_app(self, app: Flask) -> None: ...
    def init_config(self, app: Flask) -> None: ...
    def service_configs(self, app: Flask) -> type[_ServiceConfigs]: ...
    def init_services(self, app: Flask) -> None: ...
    def init_resource(self, app: Flask) -> None: ...

def finalize_app(app: Flask) -> None: ...
def api_finalize_app(app: Flask) -> None: ...
def init(app: Flask) -> None: ...
