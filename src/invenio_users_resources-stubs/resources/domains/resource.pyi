# Written by rpte-stubs. Put changes into stubs.toml, not here. 8a6d5b11d8758986
from collections.abc import Callable, Mapping
from typing import Any

from flask_resources import HTTPJSONException as HTTPJSONException, create_error_handler as create_error_handler
from invenio_i18n import lazy_gettext as _
from invenio_records_resources.resources import RecordResource as RecordResource
from invenio_users_resources.resources.domains.config import DomainsResourceConfig
from invenio_users_resources.services.domains.service import DomainsService

class DomainsResource(RecordResource):
    error_handlers: Mapping[type[Exception], Callable[..., Any]]
    config: DomainsResourceConfig | type[DomainsResourceConfig]  # type: ignore
    service: DomainsService  # type: ignore
