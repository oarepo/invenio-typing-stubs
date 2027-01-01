# Written by rpte-stubs. Put changes into stubs.toml, not here. 2ab9ab226a68f25e
from datetime import datetime
from typing import Any

import click
from celery.schedules import crontab
from click.core import Context, Option
from flask.cli import with_appcontext
from invenio_access.permissions import system_identity as system_identity
from invenio_db import db as db
from invenio_jobs.models import Job as Job, Run as Run, RunStatusEnum as RunStatusEnum
from invenio_jobs.proxies import (
    current_jobs as current_jobs,
    current_jobs_logs_service as current_jobs_logs_service,
    current_jobs_service as current_jobs_service,
    current_runs_service as current_runs_service,
)

LOG_LEVEL_STYLE: dict[str, str]

def validate_celery_crontab(ctx: Context, param: Option, value: str) -> crontab: ...
def next_n_datetimes(schedule: crontab, start: datetime, n: int) -> list[datetime]: ...
def _check_task_name(task_name: str) -> bool: ...
def _get_job(job_id: str) -> Job: ...
def _get_run(instance_id: str) -> Run: ...
def _get_logs(pid_value: str) -> tuple[list[dict[str, Any]], None, list[dict[str, Any]]]: ...
@click.group(name="jobs")
def jobs() -> None: ...
@jobs.command("types")
@with_appcontext
def list_job_types() -> None: ...
@jobs.command("list")
@with_appcontext
def list_jobs() -> None: ...
@jobs.command("create")
@click.option("--title", required=True, help="Job title")
@click.option("--task", required=True, help="Task name")
@with_appcontext
def create_job(title: str, task: str) -> None: ...
@jobs.command("delete")
@click.argument("job_id")
@click.option("--yes", is_flag=True, help="Skip confirmation prompt")
@with_appcontext
def delete_job(job_id: str, yes: bool) -> None: ...
@jobs.command("runs")
@click.argument("job_id")
@with_appcontext
def list_job_runs(job_id: str) -> None: ...
def get_run_summary(run: Run) -> dict[str, int]: ...
def print_run_log_table(instance_id: str) -> None: ...
@jobs.command("log")
@click.argument("instance_id")
@click.option("-f", "--follow", is_flag=True, help="Follow run log until finished")
@with_appcontext
def print_run_log(instance_id: str, follow: bool = False, interval: int = 1) -> None: ...
@jobs.command("run")
@click.argument("job_id")
@with_appcontext
def create_run_for_job(job_id: str) -> None: ...
@jobs.command("update")
@click.argument("job_id")
@with_appcontext
def update_job(job_id: str) -> None: ...
@jobs.command("schedule")
@click.argument("job_id")
@click.option("--schedule", required=True, callback=validate_celery_crontab, help="Job schedule (crontab format)")
@click.option("--tz", help="Set different timezone for the schedule.")
@click.option("--yes", is_flag=True, help="Skip confirmation prompt")
@with_appcontext
def schedule_job(job_id: str, schedule: crontab, yes: bool, tz: str | None = None) -> None: ...
