# Written by rpte-stubs. Put changes into stubs.toml, not here. 6c32d19aa8496e37
from collections.abc import Callable
from typing import Any

from invenio_pidstore.models import PersistentIdentifier
from invenio_records.api import Record

from .proxies import current_records_rest as current_records_rest

def default_links_factory(pid: PersistentIdentifier, record: Record | None = None, **kwargs: Any) -> dict[str, str]: ...
def default_links_factory_with_additional(
    additional_links: dict[str, str],
) -> Callable[[PersistentIdentifier, Any], dict[str, str]]: ...
