# Written by rpte-stubs. Put changes into stubs.toml, not here. 28157c124c7a72d6
from typing import Any

from flask_principal import Identity
from invenio_i18n import lazy_gettext as _
from invenio_records_resources.records.api import Record
from invenio_records_resources.services.records.components import ServiceComponent as ServiceComponent
from invenio_records_resources.services.records.service import RecordService
from invenio_vocabularies.contrib.names.services import NamesService
from invenio_vocabularies.contrib.subjects.services import SubjectsService
from invenio_vocabularies.records.api import Vocabulary
from invenio_vocabularies.services.service import VocabulariesService

from ..records.models import VocabularyType as VocabularyType

type _JSON = dict[str, Any]

class VocabularyTypeComponent(ServiceComponent):
    service: VocabulariesService  # type: ignore

    def _set_type(self, data: _JSON, record: Vocabulary) -> None: ...
    def create(
        self, identity: Identity, data: _JSON | None = None, record: Vocabulary | None = None, **kwargs: Any
    ) -> None: ...
    def update(
        self, identity: Identity, data: _JSON | None = None, record: Vocabulary | None = None, **kwargs: Any
    ) -> None: ...

class PIDComponent(ServiceComponent):
    service: RecordService | NamesService | SubjectsService  # type: ignore

    def create(
        self, identity: Identity, data: _JSON | None = None, record: Record | None = None, **kwargs: Any
    ) -> None: ...

class ModelPIDComponent(PIDComponent):
    service: RecordService  # type: ignore

    def update(
        self, identity: Identity, data: _JSON | None = None, record: Record | None = None, **kwargs: Any
    ) -> None: ...
