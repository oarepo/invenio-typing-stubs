# Written by rpte-stubs. Put changes into stubs.toml, not here. 43354f471cafaf7c
from collections.abc import Callable
from types import SimpleNamespace
from typing import Any

from flask_principal import Identity
from invenio_records_resources.services import EndpointLink
from invenio_users_resources.records.api import DomainAggregate, GroupAggregate, UserAggregate
from werkzeug.local import LocalProxy

class EndpointLinkWithId(EndpointLink):
    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
    @staticmethod
    def vars(
        obj: GroupAggregate | UserAggregate | SimpleNamespace | LocalProxy, vars: dict[str, Identity | str]
    ) -> None: ...

def vars_func_set_querystring(
    func_qs: Callable[[DomainAggregate | UserAggregate, dict[str, Any]], dict[str, str]] = ...,
) -> Callable[[DomainAggregate | UserAggregate, dict[str, Any]], None]: ...
