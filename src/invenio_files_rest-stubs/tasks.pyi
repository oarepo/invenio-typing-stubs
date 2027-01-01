# Written by rpte-stubs. Put changes into stubs.toml, not here. c0ddc4768788a798
from collections.abc import Callable
from logging import Logger
from uuid import UUID

from _typeshed import Incomplete
from celery import shared_task
from flask_sqlalchemy.query import Query
from invenio_db import db as db

from .models import (
    FileInstance as FileInstance,
    Location as Location,
    MultipartObject as MultipartObject,
    ObjectVersion as ObjectVersion,
)
from .signals import file_uploaded as file_uploaded
from .utils import obj_or_import_string as obj_or_import_string

logger: Logger

def progress_updater(size: int, total: int) -> None: ...
@shared_task(ignore_result=True)
def verify_checksum(
    file_id: str,
    pessimistic: bool = False,
    chunk_size: int | None = None,
    throws: bool = True,
    checksum_kwargs: dict[str, Incomplete] | None = None,
) -> None: ...
def default_checksum_verification_files_query() -> Query: ...
@shared_task(ignore_result=True)
def schedule_checksum_verification(
    frequency: dict[str, int] | None = None,
    batch_interval: dict[str, int] | None = None,
    max_count: int | None = None,
    max_size: int | None = None,
    files_query: str | None = None,
    checksum_kwargs: dict[str, Incomplete] | None = None,
) -> None: ...
@shared_task(ignore_result=True, max_retries=3, default_retry_delay=20 * 60)
def migrate_file(src_id: UUID, location_name: str, post_fixity_check: bool = False) -> None: ...
@shared_task(ignore_result=True)
def remove_file_data(file_id: str | UUID, silent: bool = True, force: bool = False) -> None: ...
@shared_task()
def merge_multipartobject(upload_id: str, version_id: str | UUID | None = None) -> str: ...
@shared_task(ignore_result=True)
def remove_expired_multipartobjects() -> None: ...
@shared_task(ignore_result=True)
def clear_orphaned_files(force_delete_check: Callable[[FileInstance], bool] = ..., limit: int = 1000) -> None: ...
