# Written by rpte-stubs. Put changes into stubs.toml, not here. 19e29f4d1cfe164a
from celery import shared_task
from invenio_search import current_search_client as current_search_client
from invenio_search.utils import prefix_index as prefix_index

@shared_task
def delete_logs() -> None: ...
