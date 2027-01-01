# Written by rpte-stubs. Put changes into stubs.toml, not here. 3ee03d0c7323d39b
from celery import shared_task
from invenio_access.permissions import system_identity as system_identity
from invenio_requests.proxies import current_user_moderation_service as current_user_moderation_service
from invenio_requests.services.user_moderation.errors import OpenRequestAlreadyExists as OpenRequestAlreadyExists
from invenio_search.engine import dsl as dsl

from .proxies import current_requests_service as current_requests_service

@shared_task
def check_expired_requests() -> None: ...
@shared_task(ignore_result=True)
def request_moderation(user_id: int) -> None: ...
