# Written by rpte-stubs. Put changes into stubs.toml, not here. dc30442eeda2e289
from collections.abc import Generator
from typing import Any

from invenio_jobs.models import Job, Run
from invenio_records_resources.services.records.facets.response import FacetsResponse
from invenio_records_resources.services.records.results import RecordItem, RecordList

from ..api import AttrDict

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
    def hits(self) -> Generator[_JSON, None, None]: ...

class JobList(List):
    @property
    def hits(self) -> Generator[_JSON, None, None]: ...

class AppLogsList(List):
    @property
    def hits(self) -> Generator[_JSON, None, None]: ...
    def to_dict(self) -> _JSON: ...
