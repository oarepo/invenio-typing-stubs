# Written by rpte-stubs. Put changes into stubs.toml, not here. d40259592ffe6332
from celery import shared_task
from invenio_db import db as db
from invenio_files_rest.models import FileInstance as FileInstance

from .utils.files import send_integrity_report_email as send_integrity_report_email

@shared_task()
def file_integrity_report() -> None: ...
