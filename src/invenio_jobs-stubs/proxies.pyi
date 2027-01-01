# Written by rpte-stubs. Put changes into stubs.toml, not here. 48c7c68bc3e2cb5a
from invenio_jobs.ext import InvenioJobs
from invenio_jobs.services.services import JobLogService, JobsService, RunsService, TasksService

current_jobs: InvenioJobs
current_jobs_service: JobsService
current_runs_service: RunsService
current_tasks_service: TasksService
current_jobs_logs_service: JobLogService
