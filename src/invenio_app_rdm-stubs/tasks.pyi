# Written by rpte-stubs. Put changes into stubs.toml, not here. b0b26cc028cdef3a
from celery import shared_task

@shared_task()
def file_integrity_report() -> None: ...
