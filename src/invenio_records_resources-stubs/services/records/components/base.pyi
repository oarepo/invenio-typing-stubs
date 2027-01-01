# Written by rpte-stubs. Put changes into stubs.toml, not here. 963fcbe67ff320a7
from typing import Any

from flask_principal import Identity
from invenio_records_resources.services.files.service import FileService
from invenio_records_resources.services.records.service import RecordService
from invenio_search.api import RecordsSearchV2

from ...base.components import BaseServiceComponent

type _JSON = dict[str, Any]

class ServiceComponent(BaseServiceComponent):
    service: FileService | RecordService

    def create(self, identity: Identity, **kwargs: Any) -> None: ...
    def read(self, identity: Identity, **kwargs: Any) -> None: ...
    def update(self, identity: Identity, **kwargs: Any) -> None: ...
    def delete(self, identity: Identity, **kwargs: Any) -> None: ...
    def search(self, identity: Identity, search: RecordsSearchV2, params: _JSON, **kwargs: Any) -> RecordsSearchV2: ...
