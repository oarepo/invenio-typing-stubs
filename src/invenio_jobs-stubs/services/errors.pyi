# Written by rpte-stubs. Put changes into stubs.toml, not here. b808390297fce6a7
from typing import Any
from uuid import UUID

from invenio_i18n import gettext as _
from invenio_jobs.models import Run, RunStatusEnum

class JobsError(Exception):
    description: str

    def __init__(self, description: str, *args: Any) -> None: ...

class JobNotFoundError(JobsError):
    def __init__(self, id: UUID) -> None: ...

class RunNotFoundError(JobsError):
    def __init__(self, id: str, job_id: UUID | None = None) -> None: ...

class RunStatusChangeError(JobsError):
    run: Run
    new_status: RunStatusEnum

    def __init__(self, run: Run, new_status: RunStatusEnum) -> None: ...

class RunTooManyResults(JobsError):
    def __init__(self, total: int, max_docs: int) -> None: ...
