# Written by rpte-stubs. Put changes into stubs.toml, not here. 2b4e0e231daf8aa5
from typing import Any

from invenio_records_resources.services.records.facets import TermsFacet as TermsFacet

from .proxies import current_audit_logs_actions_registry as current_audit_logs_actions_registry

AUDIT_LOGS_SEARCH: dict[str, list[str]]
AUDIT_LOGS_FACETS: dict[str, dict[str, Any]]
AUDIT_LOGS_SORT_OPTIONS: dict[str, dict[str, Any]]
AUDIT_LOGS_ENABLED: bool
AUDIT_LOGS_DISABLED_ACTIONS: set[str]
