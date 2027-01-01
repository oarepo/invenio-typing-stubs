# Written by rpte-stubs. Put changes into stubs.toml, not here. 04de1fed08d803e9
from typing import Any

from flask_principal import Identity
from invenio_accounts.models import DomainOrg as DomainOrg
from invenio_db import db as db
from invenio_records_resources.services.records.components import ServiceComponent as ServiceComponent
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
