# Written by rpte-stubs. Put changes into stubs.toml, not here. 861f6e2e04dfa54e
from typing import Any

from celery import shared_task
from invenio_access.permissions import system_identity as system_identity
from invenio_rdm_records.services.signals import post_publish_signal as post_publish_signal
from invenio_search.engine import dsl as dsl
from invenio_search.proxies import current_search_client as current_search_client
from invenio_search.utils import prefix_index as prefix_index
from invenio_stats.bookmark import BookmarkAPI as BookmarkAPI

from ..proxies import current_rdm_records as current_rdm_records
from .errors import EmbargoNotLiftedError as EmbargoNotLiftedError

StatsRDMReindexTask: dict[str, Any]

@shared_task(ignore_result=True)
def update_expired_embargos() -> None: ...
@shared_task(ignore_result=True)
def reindex_stats(stats_indices: list[str]) -> str: ...
@shared_task(ignore_result=True)
def send_post_published_signal(pid: str) -> None: ...
