# Written by rpte-stubs. Put changes into stubs.toml, not here. 8c6cecfef568b152
from collections.abc import Callable
from typing import Any
from uuid import UUID

from flask_principal import Identity
from invenio_jobs.api import AttrDict
from invenio_jobs.models import Job, Run
from invenio_records_resources.services import EndpointLink as EndpointLink

class JobEndpointLink(EndpointLink):
    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
    @staticmethod
    def vars(record: Job, vars: dict[str, Identity | str]) -> None: ...

class RunEndpointLink(EndpointLink):
    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
    @staticmethod
    def vars(record: AttrDict | Run, vars: dict[str, Identity | str]) -> None: ...

def vars_func_set_querystring(
    func_qs: Callable[[AttrDict | Run, dict[str, Any]], dict[str, str | UUID]] = ...,
) -> Callable[[AttrDict | Run, dict[str, Any]], None]: ...
