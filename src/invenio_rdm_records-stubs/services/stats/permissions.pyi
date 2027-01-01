# Written by rpte-stubs. Put changes into stubs.toml, not here. b469606a8bd4d777
from typing import Any

from flask_principal import Identity
from invenio_rdm_records.services.services import RDMRecordService
from werkzeug.local import LocalProxy

type _JSON = dict[str, Any]

class StatsPermissionTranslator:
    service: LocalProxy
    action_name: str
    params: dict[str, str]

    def __init__(self, action_name: str, service: RDMRecordService | None = None, **params: str) -> None: ...
    def translate_params(self, identity: Identity) -> dict[str, str]: ...
    def can(self) -> bool: ...

def permissions_policy_lookup_factory(query_name: str, params: _JSON) -> StatsPermissionTranslator: ...
