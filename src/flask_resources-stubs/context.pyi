# Written by rpte-stubs. Put changes into stubs.toml, not here. 2afa71a4511686f9
from types import TracebackType
from typing import Any

from _typeshed import Incomplete
from flask_resources.errors import HTTPJSONException
from flask_resources.resources import ResourceConfig
from flask_resources.responses import ResponseHandler

type _JSON = dict[str, Any]

def _get_context() -> ResourceRequestCtx: ...

resource_requestctx: ResourceRequestCtx

class ResourceRequestCtx(object):
    config: ResourceConfig | type[ResourceConfig]
    args: _JSON
    headers: _JSON
    data: Any
    view_args: _JSON
    accept_mimetype: str | None
    response_handler: ResponseHandler | None

    def __init__(self, config: ResourceConfig | type[ResourceConfig]) -> None: ...
    def __enter__(self) -> None: ...
    def __exit__(
        self,
        type: type[Exception | RuntimeError | HTTPJSONException] | None,
        value: Exception | RuntimeError | HTTPJSONException | None,
        traceback: TracebackType | None,
    ) -> None: ...
    def update(self, values: Incomplete) -> None: ...
