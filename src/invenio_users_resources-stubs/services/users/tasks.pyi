# Written by rpte-stubs. Put changes into stubs.toml, not here. fff70cfd8b3e3911
from _typeshed import Incomplete
from celery import shared_task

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
