# Written by rpte-stubs. Put changes into stubs.toml, not here. 25e99ddec503395f
from typing import Any
from uuid import UUID

from flask_principal import Identity
from invenio_access.permissions import system_user_id as system_user_id
from invenio_db import db as db
from invenio_db.uow import UnitOfWork
from invenio_jobs.jobs import PredefinedArgsSchema
from invenio_jobs.logging.jobs import EMPTY_JOB_CTX as EMPTY_JOB_CTX, with_job_context as with_job_context
from invenio_jobs.services.config import JobLogServiceConfig, JobsServiceConfig, RunsServiceConfig, TasksServiceConfig
from invenio_jobs.services.results import AppLogsList, Item, JobItem, JobList, List
from invenio_jobs.tasks import execute_run as execute_run
from invenio_jobs.utils import send_run_notification as send_run_notification
from invenio_records_resources.services.base import LinksTemplate as LinksTemplate
from invenio_records_resources.services.base.utils import map_search_params as map_search_params
from invenio_records_resources.services.records import RecordService as RecordService
from invenio_records_resources.services.records.config import RecordServiceConfig
from invenio_records_resources.services.uow import (
    ModelCommitOp as ModelCommitOp,
    ModelDeleteOp as ModelDeleteOp,
    TaskOp as TaskOp,
    TaskRevokeOp as TaskRevokeOp,
    unit_of_work as unit_of_work,
)

from ..api import AttrDict as AttrDict
from ..models import Job as Job, Run as Run, RunStatusEnum as RunStatusEnum, Task as Task
from .errors import (
    JobNotFoundError as JobNotFoundError,
    RunNotFoundError as RunNotFoundError,
    RunStatusChangeError as RunStatusChangeError,
)

type _JSON = dict[str, Any]

class BaseService(RecordService):
    config: RecordServiceConfig | type[RecordServiceConfig]

    def rebuild_index(self, identity: Identity, uow: UnitOfWork | None = None) -> Any: ...

class TasksService(BaseService):
    config: TasksServiceConfig  # type: ignore

    def read_registered_task_arguments(
        self, identity: Identity, registered_task_id: str
    ) -> PredefinedArgsSchema | None: ...

def get_job(job_id: UUID) -> Job: ...
def get_run(run_id: str | UUID | None = None, job_id: str | UUID | None = None) -> Run: ...

class JobsService(BaseService):
    config: JobsServiceConfig  # type: ignore

    def get(self, identity: Identity, id_: UUID, params: _JSON | None = None) -> JobItem: ...
    def create(self, identity: Identity, data: _JSON, uow: UnitOfWork | None = None) -> JobItem: ...
    def search(self, identity: Identity, params: _JSON) -> JobList: ...
    def read(self, identity: Identity, id_: UUID) -> JobItem: ...
    def update(self, identity: Identity, id_: UUID, data: _JSON, uow: UnitOfWork | None = None) -> JobItem: ...
    def delete(self, identity: Identity, id_: UUID, uow: UnitOfWork | None = None) -> bool: ...

class RunsService(BaseService):
    config: RunsServiceConfig  # type: ignore

    def get(self, identity: Identity, job_id: str, run_id: str) -> Item: ...
    def search(self, identity: Identity, job_id: UUID, params: _JSON) -> List: ...
    def read(self, identity: Identity, job_id: UUID, run_id: UUID) -> Item: ...
    def create(self, identity: Identity, job_id: UUID, data: _JSON, uow: UnitOfWork | None = None) -> Item: ...
    def add_total_entries(
        self, identity: Identity, run_id: str, job_id: str, total_entries: int, uow: UnitOfWork | None = None
    ) -> Item: ...
    def create_subtask_run(
        self,
        identity: Identity,
        parent_run_id: str,
        job_id: str,
        args: dict[str, dict[str, Any]] | None = None,
        uow: UnitOfWork | None = None,
    ) -> Item: ...
    def start_processing_subtask(
        self, identity: Identity, run_id: str, job_id: str, uow: UnitOfWork | None = None
    ) -> Item: ...
    def finalize_subtask(
        self,
        identity: Identity,
        run_id: str,
        job_id: str,
        errored_entries_count: int = 0,
        success: bool = True,
        inserted_entries_count: int = 0,
        updated_entries_count: int = 0,
        uow: UnitOfWork | None = None,
    ) -> Item: ...
    def update(
        self, identity: Identity, job_id: str | UUID, run_id: str | UUID, data: _JSON, uow: UnitOfWork | None = None
    ) -> Item: ...
    def delete(
        self, identity: Identity, job_id: str | UUID, run_id: str | UUID, uow: UnitOfWork | None = None
    ) -> bool: ...
    def stop(self, identity: Identity, job_id: UUID, run_id: UUID, uow: UnitOfWork | None = None) -> Item: ...

class JobLogService(BaseService):
    config: JobLogServiceConfig  # type: ignore

    def search(self, identity: Identity, params: _JSON) -> AppLogsList: ...
