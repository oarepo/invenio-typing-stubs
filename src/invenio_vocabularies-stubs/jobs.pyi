# Written by rpte-stubs. Put changes into stubs.toml, not here. bb43638540aefbab
from datetime import datetime
from typing import Any

from celery.app.task import Task
from flask_babel.speaklater import LazyString
from invenio_i18n import lazy_gettext as _
from invenio_jobs.jobs import JobType as JobType
from invenio_jobs.models import Job
from invenio_vocabularies.services.tasks import process_datastream as process_datastream

from .contrib.affiliations.datastreams import DATASTREAM_CONFIG_EDMO as EDMO_AFFILIATIONS_DATASTREAM_CONFIG
from .contrib.names.datastreams import ORCID_PRESET_DATASTREAM_CONFIG as ORCID_PRESET_DATASTREAM_CONFIG
from .contrib.subjects.euroscivoc.datastreams import DATASTREAM_CONFIG as EUROSCIVOC_DATASTREAM_CONFIG

type _JSON = dict[str, Any]

class ProcessDataStreamJob(JobType):
    task: Task

class ProcessRORAffiliationsJob(ProcessDataStreamJob):
    description: LazyString
    title: LazyString
    id: str

    @classmethod
    def build_task_arguments(cls, job_obj: Job, since: datetime | None = None, **kwargs: Any) -> _JSON: ...

class ProcessRORFundersJob(ProcessDataStreamJob):
    description: LazyString
    title: LazyString
    id: str

    @classmethod
    def build_task_arguments(cls, job_obj: Job, since: datetime | None = None, **kwargs: Any) -> _JSON: ...

class ImportAwardsOpenAIREJob(ProcessDataStreamJob):
    description: LazyString
    title: LazyString
    id: str

    @classmethod
    def build_task_arguments(cls, job_obj: Job, since: datetime | None = None, **kwargs: Any) -> _JSON: ...

class UpdateAwardsCordisJob(ProcessDataStreamJob):
    description: LazyString
    title: LazyString
    id: str

    @classmethod
    def build_task_arguments(cls, job_obj: Job, since: datetime | None = None, **kwargs: Any) -> _JSON: ...

class ImportORCIDJob(ProcessDataStreamJob):
    description: LazyString
    title: LazyString
    id: str

    @classmethod
    def build_task_arguments(cls, job_obj: Job, since: datetime | None = None, **kwargs: Any) -> _JSON: ...
    @classmethod
    def _build_task_arguments(
        cls, job_obj: Job, since: datetime | None = None, custom_args: dict[str, Any] | None = None, **kwargs: Any
    ) -> dict[str, Any]: ...

class ImportEuroSciVocSubjectsJob(ProcessDataStreamJob):
    description: LazyString
    title: LazyString
    id: str

    @classmethod
    def build_task_arguments(cls, job_obj: Job, since: datetime | None = None, **kwargs: Any) -> _JSON: ...

class ImportEDMOAffiliationsJob(ProcessDataStreamJob):
    description: LazyString
    title: LazyString
    id: str

    @classmethod
    def build_task_arguments(cls, job_obj: Job, since: datetime | None = None, **kwargs: Any) -> _JSON: ...
