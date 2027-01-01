# Written by rpte-stubs. Put changes into stubs.toml, not here. e47481365f5b7eb1
from typing import Any

from flask_babel.speaklater import LazyString

from .services.permissions import (
    JobLogsPermissionPolicy,
    JobPermissionPolicy,
    RunPermissionPolicy,
    TasksPermissionPolicy,
)

JOBS_TASKS_PERMISSION_POLICY = TasksPermissionPolicy
JOBS_PERMISSION_POLICY = JobPermissionPolicy
JOBS_RUNS_PERMISSION_POLICY = RunPermissionPolicy
APP_LOGS_PERMISSION_POLICY = JobLogsPermissionPolicy

JOBS_FACETS: dict[str, dict[str, str | LazyString]]
JOBS_QUEUES: dict[str, dict[str, LazyString | str]]
JOBS_DEFAULT_QUEUE: str | None
JOBS_SORT_OPTIONS: dict[str, dict[str, Any]]
JOBS_SEARCH: dict[str, list[str]]
JOBS_LOGGING_LEVEL: str
JOBS_LOGGING: bool
JOBS_LOGGING_INDEX: str
JOBS_LOGGING_RETENTION_DAYS: int
JOBS_LOGS_MAX_RESULTS: int
JOBS_LOGS_BATCH_SIZE: int
