# Written by rpte-stubs. Put changes into stubs.toml, not here. c5446042e70ac5bf
from flask_principal import Identity
from invenio_accounts.models import Domain as Domain
from invenio_db import db as db
from invenio_db.uow import UnitOfWork
from invenio_records_resources.services import RecordService as RecordService
from invenio_users_resources.services.domains.config import DomainsServiceConfig

class DomainsService(RecordService):
    config: DomainsServiceConfig  # type: ignore

    def rebuild_index(self, identity: Identity, uow: UnitOfWork | None = None) -> bool: ...
