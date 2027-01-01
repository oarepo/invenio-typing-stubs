# Written by rpte-stubs. Put changes into stubs.toml, not here. ef441db4287664a3
from celery import shared_task
from invenio_accounts.models import (
    Domain as Domain,
    DomainCategory as DomainCategory,
    DomainStatus as DomainStatus,
    User as User,
)
from invenio_db import db as db
from invenio_search.engine import search as search

from ...proxies import (
    current_domains_service as current_domains_service,
    current_users_service as current_users_service,
)

@shared_task(ignore_result=True)
def reindex_domains(domain_ids: list[int]) -> None: ...
@shared_task(ignore_result=True)
def delete_domains(domain_ids: list[int]) -> None: ...
@shared_task
def import_domain_blocklist(url: str, source_name: str) -> None: ...
def download_blocklist(url: str) -> list[str] | set[str]: ...
