# Written by rpte-stubs. Put changes into stubs.toml, not here. aba66486d9b0f7f9
from typing import Any

from _typeshed import Incomplete
from flask_principal import Identity
from invenio_rdm_records.services.services import RDMRecordService
from invenio_stats import current_stats as current_stats

from ...proxies import current_rdm_records_service as records_service

type _JSON = dict[str, Any]

class StatsPermissionTranslator:
    service: Incomplete
    action_name: str
    params: dict[str, str]

    def __init__(self, action_name: str, service: RDMRecordService | None = None, **params: str) -> None: ...
    def translate_params(self, identity: Identity) -> dict[str, str]: ...
    def can(self) -> bool: ...

def permissions_policy_lookup_factory(query_name: str, params: _JSON) -> StatsPermissionTranslator: ...
