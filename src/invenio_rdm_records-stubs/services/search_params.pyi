# Written by rpte-stubs. Put changes into stubs.toml, not here. 1ddcec430dfeb400
from typing import Any

from flask_principal import Identity
from invenio_access.permissions import authenticated_user as authenticated_user
from invenio_rdm_records.records.systemfields.deletion_status import (
    RecordDeletionStatusEnum as RecordDeletionStatusEnum,
)
from invenio_rdm_records.services.generators import AccessGrant as AccessGrant
from invenio_records_resources.services.records.params.base import ParamInterpreter as ParamInterpreter
from invenio_search.api import RecordsSearchV2
from invenio_search.engine import dsl as dsl
from opensearch_dsl.query import Terms

type _JSON = dict[str, Any]

class StatusParam(ParamInterpreter):
    def apply(self, identity: Identity, search: RecordsSearchV2, params: _JSON) -> RecordsSearchV2: ...

class PublishedRecordsParam(ParamInterpreter):
    def apply(self, identity: Identity, search: RecordsSearchV2, params: _JSON) -> RecordsSearchV2: ...

class SharedOrMyDraftsParam(ParamInterpreter):
    def _generate_shared_with_me_query(self, identity: Identity) -> Terms: ...
    def apply(self, identity: Identity, search: RecordsSearchV2, params: _JSON) -> RecordsSearchV2: ...

class MetricsParam(ParamInterpreter):
    def apply(self, identity: Identity, search: RecordsSearchV2, params: _JSON) -> RecordsSearchV2: ...
