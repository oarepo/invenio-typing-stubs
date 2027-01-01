# Written by rpte-stubs. Put changes into stubs.toml, not here. e2ac1db5b72c77e4
from abc import ABC
from datetime import datetime
from typing import Any

from celery.app.task import Task
from flask_babel.speaklater import LazyString
from invenio_i18n import gettext as _
from invenio_jobs.models import Job
from marshmallow import Schema
from marshmallow.fields import String
from marshmallow.schema import Schema as _Schema
from marshmallow_utils.fields.tzdatetime import TZDateTime as _TZDateTime

class PredefinedArgsSchema(Schema):
    job_arg_schema: String
    since: _TZDateTime

class JobType(ABC):
    id: str | None
    title: LazyString | str | None
    description: LazyString | str | None
    task: Task | None
    arguments_schema: type[_Schema]

    @classmethod
    def create(
        cls,
        job_cls_name: str,
        arguments_schema: type[PredefinedArgsSchema] | None,
        id_: str,
        task: Task,
        description: LazyString,
        title: LazyString,
        attrs: dict[str, Any] | None = None,
    ) -> type[JobType]: ...
    @classmethod
    def build_task_arguments(cls, job_obj: Job, since: datetime | None = None, **kwargs: Any) -> dict[str, Any]: ...
    @classmethod
    def _build_task_arguments(
        cls, job_obj: Job, since: datetime | None = None, custom_args: dict[str, Any] | None = None, **kwargs: Any
    ) -> dict[str, dict[str, list[dict[str, Any]]]]: ...
