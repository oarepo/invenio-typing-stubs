# Written by rpte-stubs. Put changes into stubs.toml, not here. 5dd6b97faefa8981
from flask_principal import Identity
from invenio_db.uow import UnitOfWork
from invenio_records_resources.services import RecordService
from invenio_users_resources.services.domains.config import DomainsServiceConfig

class DomainsService(RecordService):
    config: DomainsServiceConfig  # type: ignore

    def rebuild_index(self, identity: Identity, uow: UnitOfWork | None = None) -> bool: ...
