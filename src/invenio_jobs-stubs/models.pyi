# Written by rpte-stubs. Put changes into stubs.toml, not here. af1cfb3ca00d7334
import enum
from datetime import datetime, timedelta
from typing import Any, Never, Self
from uuid import UUID

from celery.schedules import crontab
from flask_sqlalchemy.model import Model
from invenio_accounts.models import User as User
from invenio_db import db as db
from invenio_jobs.jobs import JobType
from invenio_jobs.proxies import current_jobs as current_jobs
from invenio_jobs.utils import job_arg_json_dumper as job_arg_json_dumper
from invenio_users_resources.records import UserAggregate as UserAggregate
from sqlalchemy.orm.attributes import InstrumentedAttribute
from sqlalchemy.orm.dynamic import AppenderQuery
from sqlalchemy.sql.schema import Index
from sqlalchemy.sql.sqltypes import JSON as _JSON2
from werkzeug.utils import cached_property

JSON: _JSON2

def _dump_dict(model: Model) -> dict[str, Any]: ...
def _split_task_arguments(
    task_arguments: dict[str, dict[str, Any]] | None = None,
) -> tuple[dict[str, dict[str, Any]], None]: ...

class Job(db.Model, db.Timestamp):
    __tablename__: str
    id: InstrumentedAttribute[UUID]
    active: InstrumentedAttribute[bool]
    title: InstrumentedAttribute[str]
    description: InstrumentedAttribute[str | None]
    task: InstrumentedAttribute[str | None]
    default_queue: InstrumentedAttribute[str | None]
    schedule: InstrumentedAttribute[Any | None]
    run_args: InstrumentedAttribute[Any | None]
    notifications: InstrumentedAttribute[Any | None]

    @cached_property
    def last_run(self) -> Run | dict[Never, Never]: ...
    @cached_property
    def last_runs(self) -> dict[str, Any]: ...
    @property
    def default_args(self) -> dict[str, Any]: ...
    @property
    def parsed_schedule(self) -> crontab | timedelta | None: ...
    def set_run_args(self, value: dict[str, Any]) -> None: ...
    def dump(self) -> dict[str, bool | datetime | str | UUID | None]: ...

class RunStatusEnum(enum.Enum):
    QUEUED = "Q"
    RUNNING = "R"
    SUCCESS = "S"
    FAILED = "F"
    WARNING = "W"
    CANCELLING = "C"
    CANCELLED = "X"
    PARTIAL_SUCCESS = "P"

class Run(db.Model, db.Timestamp):
    __tablename__: str
    __table_args__: tuple[Index]
    id: InstrumentedAttribute[str | UUID]
    job_id: InstrumentedAttribute[UUID | None]
    job: InstrumentedAttribute[Job | None]
    started_by_id: InstrumentedAttribute[int | None]
    _started_by: InstrumentedAttribute[User | None]

    @property
    def started_by(self) -> UserAggregate | None: ...

    started_at: InstrumentedAttribute[datetime | None]
    finished_at: InstrumentedAttribute[datetime | None]
    task_id: InstrumentedAttribute[str | UUID | None]
    status: InstrumentedAttribute[RunStatusEnum]
    message: InstrumentedAttribute[str | None]
    title: InstrumentedAttribute[str | None]
    args: InstrumentedAttribute[dict[str, dict[str, list[dict[str, Any]]]]]
    queue: InstrumentedAttribute[str]
    parent_run_id: InstrumentedAttribute[UUID | None]
    subtasks: InstrumentedAttribute[AppenderQuery[Run]]
    subtasks_closed: InstrumentedAttribute[bool]
    total_subtasks: InstrumentedAttribute[int]
    completed_subtasks: InstrumentedAttribute[int]
    failed_subtasks: InstrumentedAttribute[int]
    errored_entries: InstrumentedAttribute[int]
    inserted_entries: InstrumentedAttribute[int]
    updated_entries: InstrumentedAttribute[int]
    total_entries: InstrumentedAttribute[int]

    @classmethod
    def create(cls, job: Job, **kwargs: Any) -> Self: ...
    @classmethod
    def generate_args(
        cls, job: Job, task_arguments: dict[str, dict[str, Any]] | None = None
    ) -> dict[str, dict[str, list[dict[str, Any]]]]: ...
    def dump(self) -> dict[str, Any]: ...

class Task:
    _all_tasks: None
    _obj: type[JobType]

    def __init__(self, obj: type[JobType]) -> None: ...
    def __getattr__(self, name: str) -> Any: ...
    @cached_property
    def description(self) -> str: ...
    @classmethod
    def all(cls) -> dict[str, type[JobType]]: ...
    @classmethod
    def get(cls, id_: str) -> Self: ...
