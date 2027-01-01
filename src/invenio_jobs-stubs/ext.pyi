# Written by rpte-stubs. Put changes into stubs.toml, not here. e4ee239fa9e0a481
from collections.abc import Generator

from flask.app import Flask
from flask_babel.speaklater import LazyString
from invenio_jobs.jobs import JobType

from .registry import JobsRegistry
from .resources import JobLogResource, JobsResource, RunsResource, TasksResource
from .services import JobLogService, JobsService, RunsService, TasksService

class InvenioJobs:
    entry_point_group: str
    registry: JobsRegistry
    service: JobsService
    runs_service: RunsService
    tasks_service: TasksService
    jobs_log_service: JobLogService
    jobs_resource: JobsResource
    runs_resource: RunsResource
    tasks_resource: TasksResource
    job_log_resource: JobLogResource

    def __init__(self, app: Flask | None = None) -> None: ...
    def init_app(self, app: Flask, entry_point_group: str = "invenio_jobs.jobs") -> None: ...
    def init_config(self, app: Flask) -> None: ...
    def init_services(self, app: Flask) -> None: ...
    def init_resource(self, app: Flask) -> None: ...
    def load_entry_point_group(self) -> Generator[type[JobType], None, None]: ...
    @property
    def queues(self) -> dict[str, dict[str, LazyString | str]]: ...
    @property
    def default_queue(self) -> str: ...
    @property
    def tasks(self) -> dict[str, type[JobType]]: ...
    @property
    def jobs(self) -> dict[str, type[JobType]]: ...

def finalize_app(app: Flask) -> None: ...
