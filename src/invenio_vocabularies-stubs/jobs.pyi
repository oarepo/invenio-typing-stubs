# Written by rpte-stubs. Put changes into stubs.toml, not here. 49e7d41a2c97a8b4
from collections.abc import Callable
from datetime import datetime
from typing import Any

from celery.app.task import Task
from flask_babel.speaklater import LazyString
from invenio_jobs.jobs import JobType
from invenio_jobs.models import Job
from invenio_vocabularies.datastreams.datastreams import StreamEntry

class ProcessDataStreamJob(JobType):
    task: Task

class ProcessRORAffiliationsJob(ProcessDataStreamJob):
    description: LazyString
    title: LazyString
    id: str

    @classmethod
    def build_task_arguments(
        cls, job_obj: Job, since: datetime | None = None, **kwargs: Any
    ) -> dict[
        str, dict[str, list[dict[str, dict[str, datetime | None | dict[str, dict[str, bool] | str] | str] | str]]]
    ]: ...

class ProcessRORFundersJob(ProcessDataStreamJob):
    description: LazyString
    title: LazyString
    id: str

    @classmethod
    def build_task_arguments(
        cls, job_obj: Job, since: datetime | None = None, **kwargs: Any
    ) -> dict[
        str, dict[str, list[dict[str, dict[str, datetime | None | dict[str, dict[str, bool] | str] | str] | str]]]
    ]: ...

class ImportAwardsOpenAIREJob(ProcessDataStreamJob):
    description: LazyString
    title: LazyString
    id: str

    @classmethod
    def build_task_arguments(
        cls, job_obj: Job, since: datetime | None = None, **kwargs: Any
    ) -> dict[
        str,
        dict[
            str,
            list[dict[str, str | dict[str, str | list[str] | dict[str, str]]]]
            | list[str | Callable[[StreamEntry], bool]]
            | None,
        ],
    ]: ...

class UpdateAwardsCordisJob(ProcessDataStreamJob):
    description: LazyString
    title: LazyString
    id: str

    @classmethod
    def build_task_arguments(
        cls, job_obj: Job, since: datetime | None = None, **kwargs: Any
    ) -> dict[str, dict[str, list[dict[str, dict[str, dict[str, dict[str, bool] | str] | str] | str]]]]: ...

class ImportORCIDJob(ProcessDataStreamJob):
    description: LazyString
    title: LazyString
    id: str

    @classmethod
    def build_task_arguments(
        cls, job_obj: Job, since: datetime | None = None, **kwargs: Any
    ) -> dict[str, dict[str, Any]]: ...
    @classmethod
    def _build_task_arguments(
        cls, job_obj: Job, since: datetime | None = None, custom_args: dict[str, Any] | None = None, **kwargs: Any
    ) -> dict[str, Any]: ...

class ImportEuroSciVocSubjectsJob(ProcessDataStreamJob):
    description: LazyString
    title: LazyString
    id: str

    @classmethod
    def build_task_arguments(
        cls, job_obj: Job, since: datetime | None = None, **kwargs: Any
    ) -> dict[str, dict[str, list[dict[str, Any]]]]: ...

class ImportEDMOAffiliationsJob(ProcessDataStreamJob):
    description: LazyString
    title: LazyString
    id: str

    @classmethod
    def build_task_arguments(
        cls, job_obj: Job, since: datetime | None = None, **kwargs: Any
    ) -> dict[str, dict[str, list[dict[str, Any]]]]: ...
