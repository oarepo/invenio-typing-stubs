# Written by rpte-stubs. Put changes into stubs.toml, not here. 4f3109c508635e53
from typing import Any

from invenio_access.permissions import system_identity as system_identity
from invenio_db.uow import UnitOfWork
from invenio_pidstore.errors import PIDDoesNotExistError as PIDDoesNotExistError
from invenio_records_resources.services.uow import TaskOp as TaskOp
from invenio_vocabularies.proxies import current_service as current_service

from ...proxies import current_rdm_records_service as current_rdm_records_service
from .tasks import (
    delete_record as delete_record,
    restore_record as restore_record,
    user_block_cleanup as user_block_cleanup,
    user_restore_cleanup as user_restore_cleanup,
)
from .utils import get_user_records as get_user_records

def on_block(user_id: int, uow: UnitOfWork | None = None, **kwargs: Any) -> None: ...
def on_restore(user_id: int, uow: UnitOfWork | None = None, **kwargs: Any) -> None: ...
def on_approve(user_id: int, uow: UnitOfWork | None = None, **kwargs: Any) -> None: ...
