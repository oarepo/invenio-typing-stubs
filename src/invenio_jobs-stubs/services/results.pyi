# Written by rpte-stubs. Put changes into stubs.toml, not here. 2a0dc433ce9f0112
from collections.abc import Iterator
from typing import Any

from invenio_i18n import gettext as _
from invenio_jobs.models import Job, Run
from invenio_jobs.utils import job_arg_json_dumper as job_arg_json_dumper
from invenio_records_resources.services.records.facets.response import FacetsResponse
from invenio_records_resources.services.records.results import RecordItem as RecordItem, RecordList as RecordList

from ..api import AttrDict as AttrDict

type _JSON = dict[str, Any]

class Item(RecordItem):
    _record: AttrDict | Run

    @property
    def id(self) -> str: ...

class JobItem(Item):
    _data: dict[str, Any] | None
    _record: Job  # type: ignore

    @property
    def data(self) -> _JSON: ...

class List(RecordList):
    @property
    def items(self) -> FacetsResponse | list[Job | Run]: ...
    @property
    def total(self) -> int: ...
    @property
    def aggregations(self) -> dict[str, dict[str, Any]] | None: ...
    @property
    def hits(self) -> Iterator[_JSON]: ...

class JobList(List):
    @property
    def hits(self) -> Iterator[_JSON]: ...

class AppLogsList(List):
    @property
    def hits(self) -> Iterator[_JSON]: ...
    def to_dict(self) -> _JSON: ...
