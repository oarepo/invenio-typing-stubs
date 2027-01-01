# Written by rpte-stubs. Put changes into stubs.toml, not here. 54a7b706659e1ffb
import logging
from _contextvars import ContextVar as _ContextVar
from collections.abc import Callable, Generator
from contextlib import contextmanager
from logging import LogRecord
from typing import Any

from _typeshed import Incomplete
from flask.app import Flask
from invenio_jobs.services import JobLogEntrySchema as JobLogEntrySchema
from invenio_logging.ext import InvenioLoggingBase as InvenioLoggingBase
from invenio_search import current_search_client as current_search_client
from invenio_search.utils import prefix_index as prefix_index

from .. import config as config

EMPTY_JOB_CTX: object
job_context: _ContextVar

class ContextAwareOSHandler(logging.Handler):
    def emit(self, record: LogRecord) -> None: ...
    def enrich_log(self, record: LogRecord) -> dict[str, Any]: ...
    def index_in_os(self, log_data: dict[str, Any]) -> None: ...

@contextmanager
def set_job_context(data: object | dict[str, str | None]) -> Generator[_ContextVar, None, None]: ...
def with_job_context(
    base_context: object | dict[str, str | None],
) -> Callable[[Callable[..., Incomplete]], Callable[..., Incomplete]]: ...

class InvenioLoggingJobs(InvenioLoggingBase):
    def init_app(self, app: Flask) -> None: ...
    def init_config(self, app: Flask) -> None: ...
    def install_handler(self, app: Flask) -> None: ...
    def before_request(self) -> None: ...
    def teardown_request(self) -> None: ...
