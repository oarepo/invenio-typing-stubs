# Written by rpte-stubs. Put changes into stubs.toml, not here. 0d35a688f06d2e07
from typing import Any, Self
from uuid import UUID

from celery.beat import ScheduleEntry, Scheduler
from invenio_access.permissions import system_user_id as system_user_id
from invenio_db import db as db
from invenio_jobs.models import Job as Job, Run as Run
from invenio_jobs.tasks import execute_run as execute_run
from invenio_jobs.utils import job_arg_json_dumper as job_arg_json_dumper
from kombu.messaging import Producer

class JobEntry(ScheduleEntry):
    job: Job | None

    def __init__(self, job: Job, *args: Any, **kwargs: Any) -> None: ...
    @classmethod
    def from_job(cls, job: Job) -> Self: ...

class RunScheduler(Scheduler):
    Entry: type[JobEntry]
    entries: dict[UUID, JobEntry]

    @property
    def schedule(self) -> dict[UUID, JobEntry]: ...
    def setup_schedule(self) -> None: ...
    def reserve(self, entry: JobEntry) -> JobEntry: ...
    def apply_entry(self, entry: JobEntry, producer: Producer | None = None) -> None: ...
    def sync(self) -> None: ...
    def create_run(self, entry: JobEntry) -> Run: ...
