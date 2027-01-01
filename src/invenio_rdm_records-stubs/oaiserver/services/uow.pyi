# Written by rpte-stubs. Put changes into stubs.toml, not here. daa6b559245d4bd9
from invenio_db import db as db
from invenio_db.uow import UnitOfWork
from invenio_oaiserver.models import OAISet
from invenio_records_resources.services.uow import Operation as Operation

class OAISetCommitOp(Operation):
    _oai_set: OAISet

    def __init__(self, oai_set: OAISet) -> None: ...
    def on_register(self, uow: UnitOfWork) -> None: ...

class OAISetDeleteOp(Operation):
    _oai_set: OAISet

    def __init__(self, oai_set: OAISet) -> None: ...
    def on_register(self, uow: UnitOfWork) -> None: ...
