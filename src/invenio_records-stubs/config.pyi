# Written by rpte-stubs. Put changes into stubs.toml, not here. 72b596c3c1d3288f
from collections.abc import Mapping

from _typeshed import Incomplete
from jsonresolver.contrib.base import RefResolverBase
from werkzeug.local import LocalProxy

RECORDS_VALIDATION_TYPES: dict[str, type[Incomplete] | tuple[type[Incomplete], ...]]
RECORDS_REFRESOLVER_CLS: str | type[RefResolverBase] | None
RECORDS_REFRESOLVER_STORE: str | Mapping[str, Incomplete] | LocalProxy | None
