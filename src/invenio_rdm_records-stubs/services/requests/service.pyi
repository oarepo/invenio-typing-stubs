# Written by rpte-stubs. Put changes into stubs.toml, not here. 49abdb8deb6624f4
from typing import Any

from flask_principal import Identity
from invenio_rdm_records.records.api import RDMRecord
from invenio_rdm_records.services.config import RDMRecordRequestsConfig
from invenio_records_resources.services import Service as Service
from invenio_requests import current_requests_service as current_requests_service
from invenio_requests.services.requests.results import RequestList
from invenio_search.engine import dsl as dsl
from opensearch_dsl.query import Query

type _JSON = dict[str, Any]

class RecordRequestsService(Service):
    config: RDMRecordRequestsConfig  # type: ignore

    @property
    def record_cls(self) -> type[RDMRecord]: ...
    def search(
        self,
        identity: Identity,
        record_pid: str,
        params: _JSON | None = None,
        search_preference: str | None = None,
        expand: bool = False,
        extra_filter: Query | None = None,
        **kwargs: Any,
    ) -> RequestList: ...
