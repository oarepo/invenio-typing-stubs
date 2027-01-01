# Written by rpte-stubs. Put changes into stubs.toml, not here. 8cdc2eb6fa1ef16e
from celery import shared_task
from invenio_communities.proxies import current_identities_cache as current_identities_cache

@shared_task
def clear_cache() -> None: ...
