# Written by rpte-stubs. Put changes into stubs.toml, not here. 5fd32cab924516c4
from typing import Any

from flask_principal import Identity
from invenio_accounts.models import User
from invenio_rdm_records.records.api import RDMParent, RDMRecord

def get_or_create_user(email: str) -> User: ...

class ChainObject:
    _objs: tuple[RDMParent, RDMRecord]
    _aliases: dict[str, RDMParent | RDMRecord]

    def __init__(
        self, *objs: RDMParent | RDMRecord, aliases: dict[str, RDMParent | RDMRecord] | None = None
    ) -> None: ...
    def __getattr__(self, name: str) -> Any: ...
    def __getitem__(self, key: str) -> dict[str, Any]: ...
    def get(self, key: str, default: dict[str, Any] | None = None) -> dict[str, Any] | None: ...

def verify_token(identity: Identity) -> None: ...
def simple_deepcopy(
    data: bool | dict[str, Any] | float | int | list[dict[str, Any] | str] | str | None,
) -> bool | dict[str, Any] | float | int | list[dict[str, Any] | float | str] | str | None: ...
def very_simple_deepcopy(
    data: bool | dict[str, Any] | float | int | list[dict[str, Any] | str] | str | None,
) -> bool | dict[str, Any] | float | int | list[dict[str, Any] | str] | str | None: ...
