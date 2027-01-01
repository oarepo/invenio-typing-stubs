# Written by rpte-stubs. Put changes into stubs.toml, not here. d8d5ed2f57b444a4
from typing import Any

from flask_principal import Identity
from invenio_records_resources.services.records.components import ServiceComponent
from invenio_users_resources.records.api import DomainAggregate
from invenio_users_resources.services.domains.service import DomainsService

type _JSON = dict[str, Any]

class DomainComponent(ServiceComponent):
    service: DomainsService  # type: ignore

    def create(
        self,
        identity: Identity,
        data: _JSON | None = None,
        record: DomainAggregate | None = None,
        errors: list[dict[str, Any]] | None = None,
        **kwargs: Any,
    ) -> None: ...
    def update(
        self, identity: Identity, data: _JSON | None = None, record: DomainAggregate | None = None, **kwargs: Any
    ) -> None: ...
    def _handle_org(self, data: _JSON, record: DomainAggregate) -> None: ...
