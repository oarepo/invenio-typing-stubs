# Written by rpte-stubs. Put changes into stubs.toml, not here. 04580c805be74cb3
from _hashlib import HASH
from io import IOBase
from uuid import UUID

from celery import shared_task
from invenio_access.permissions import system_identity as system_identity
from invenio_db import db as db
from invenio_files_rest.models import FileInstance as FileInstance, ObjectVersion as ObjectVersion
from invenio_files_rest.proxies import current_files_rest as current_files_rest

from ...proxies import current_service_registry as current_service_registry
from ...services.errors import FileKeyNotFoundError as FileKeyNotFoundError
from ..errors import TransferException as TransferException

def discard_failed_upload(file_instance_id: str | UUID, uri: str | None) -> None: ...
@shared_task(ignore_result=True)
def fetch_file(service_id: str, record_id: str, file_key: str, file_record_id: str | None = None) -> None: ...
@shared_task(ignore_result=True, acks_late=True, retry_backoff=True, max_retries=10, autoretry_for=(Exception,))
def cleanup_failed_upload(file_instance_id: str, uri: str) -> None: ...
@shared_task(ignore_result=True, acks_late=True, retry_backoff=True, max_retries=10, autoretry_for=(Exception,))
def recompute_multipart_checksum_task(file_instance_id: str) -> None: ...
def compute_checksum(file_stream: IOBase, object_checksum: HASH, part_size: int) -> bytes | None: ...
