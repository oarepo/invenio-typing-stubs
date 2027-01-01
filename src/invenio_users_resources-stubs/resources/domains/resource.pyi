# Written by rpte-stubs. Put changes into stubs.toml, not here. 4be9d9feea41dab3
from collections.abc import Callable
from typing import Any

from invenio_records_resources.resources import RecordResource
from invenio_users_resources.resources.domains.config import DomainsResourceConfig
from invenio_users_resources.services.domains.service import DomainsService

class DomainsResource(RecordResource):
    error_handlers: dict[type[Exception], Callable[..., Any]]
    config: type[DomainsResourceConfig]  # type: ignore
    service: DomainsService  # type: ignore
