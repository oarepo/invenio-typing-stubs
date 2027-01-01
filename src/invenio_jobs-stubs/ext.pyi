# Written by rpte-stubs. Put changes into stubs.toml, not here. 23fdab5570e6b7df
from collections.abc import Iterator

from flask.app import Flask
from flask_babel.speaklater import LazyString
from invenio_base.utils import entry_points as entry_points
from invenio_jobs.jobs import JobType

from . import config as config
from .registry import JobsRegistry as JobsRegistry
from .resources import (
    JobLogResource as JobLogResource,
    JobLogResourceConfig as JobLogResourceConfig,
    JobsResource as JobsResource,
    JobsResourceConfig as JobsResourceConfig,
    RunsResource as RunsResource,
    RunsResourceConfig as RunsResourceConfig,
    TasksResource as TasksResource,
    TasksResourceConfig as TasksResourceConfig,
)
from .services import (
    JobLogService as JobLogService,
    JobLogServiceConfig as JobLogServiceConfig,
    JobsService as JobsService,
    JobsServiceConfig as JobsServiceConfig,
    RunsService as RunsService,
    RunsServiceConfig as RunsServiceConfig,
    TasksService as TasksService,
    TasksServiceConfig as TasksServiceConfig,
)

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
    def load_entry_point_group(self) -> Iterator[type[JobType]]: ...
    @property
    def queues(self) -> dict[str, dict[str, LazyString | str]]: ...
    @property
    def default_queue(self) -> str: ...
    @property
    def tasks(self) -> dict[str, type[JobType]]: ...
    @property
    def jobs(self) -> dict[str, type[JobType]]: ...

def finalize_app(app: Flask) -> None: ...
