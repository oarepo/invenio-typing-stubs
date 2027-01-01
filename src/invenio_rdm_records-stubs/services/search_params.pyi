# Written by rpte-stubs. Put changes into stubs.toml, not here. a30949ca5b30f32d
from typing import Any

from flask_principal import Identity
from invenio_records_resources.services.records.params.base import ParamInterpreter
from invenio_search.api import RecordsSearchV2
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
