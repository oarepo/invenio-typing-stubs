# Written by rpte-stubs. Put changes into stubs.toml, not here. 1bd4911c4f8e1ca2
from _typeshed import Incomplete
from celery import shared_task
from invenio_accounts.proxies import current_datastore as current_datastore
from invenio_records_resources.services.uow import UnitOfWork as UnitOfWork
from invenio_records_resources.tasks import send_change_notifications as send_change_notifications
from invenio_search.engine import search as search
from invenio_users_resources.services.users.lock import ModerationMutex as ModerationMutex

from ...proxies import (
    current_actions_registry as current_actions_registry,
    current_users_service as current_users_service,
)
from ...records.api import UserAggregate as UserAggregate

renewal_timeout: int

@shared_task(ignore_result=True)
def reindex_users(user_ids: list[int]) -> None: ...
@shared_task(ignore_result=True)
def unindex_users(user_ids: list[int]) -> None: ...
@shared_task(ignore_result=True, acks_late=True, retry=True)
def execute_moderation_actions(
    user_id: int | None = None,
    action: str | None = None,
    actor_id: int | str | None = None,
    data: dict[str, Incomplete] | None = None,
) -> None: ...
@shared_task(ignore_result=True, acks_late=True, retry=True)
def execute_reset_password_email(
    user_id: int | None = None, token: str | None = None, reset_link: str | None = None
) -> None: ...
