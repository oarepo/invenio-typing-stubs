# Written by rpte-stubs. Put changes into stubs.toml, not here. c92f05047cc5bbcd
from types import SimpleNamespace
from typing import Any

from _typeshed import Incomplete
from flask.app import Flask
from sentry_sdk.transport import HttpTransport

from . import config as config
from .ext import InvenioLoggingBase as InvenioLoggingBase

class InvenioLoggingSentry(InvenioLoggingBase):
    def init_app(self, app: Flask) -> None: ...
    def init_config(self, app: Flask) -> None: ...
    def install_handler(self, app: Flask) -> None: ...
    def install_sentry_sdk_handler(
        self, app: Flask, logging_exclusions: tuple[str, str, str, str, str, str], level: int
    ) -> None: ...
    def add_request_id_sentry_python(self, event: dict[str, Any], hint: dict[str, Any]) -> dict[str, Any]: ...

class LegacyStoreTransport(HttpTransport):
    _STORE_ENDPOINT: SimpleNamespace

    def _send_envelope(self, envelope: Incomplete) -> None: ...
