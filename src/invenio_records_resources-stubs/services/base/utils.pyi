# Written by rpte-stubs. Put changes into stubs.toml, not here. 92ca8654c0b6f9c1
from typing import Any

from _typeshed import Incomplete
from invenio_records_resources.services.records.config import SearchOptions

type _JSON = dict[str, Any]

def map_search_params(service_search_config: type[Incomplete | SearchOptions], params: _JSON) -> dict[str, Any]: ...
