# Written by rpte-stubs. Put changes into stubs.toml, not here. ee141f2495ae50c8
from typing import Any, Literal, overload

from flask_principal import Identity
from invenio_accounts.models import User
from invenio_accounts.proxies import current_datastore as current_datastore
from invenio_db import db as db
from invenio_i18n import _ as _
from invenio_rdm_records.records.api import RDMParent, RDMRecord
from invenio_records_resources.records.api import Record
from invenio_users_resources.services.users.tasks import reindex_users as reindex_users

from .requests.access.permissions import AccessRequestTokenNeed as AccessRequestTokenNeed
from .secret_links import LinkNeed as LinkNeed, SecretLink as SecretLink
from .tokens import RATNeed as RATNeed, validate_rat as validate_rat
from .tokens.errors import (
    InvalidTokenSubjectError as InvalidTokenSubjectError,
    RATFeatureDisabledError as RATFeatureDisabledError,
    TokenDecodeError as TokenDecodeError,
)

type _JSON = dict[str, Any]

def get_or_create_user(email: str) -> User: ...

class ChainObject:
    _objs: tuple[RDMParent, RDMRecord]
    _aliases: dict[str, RDMParent | RDMRecord]

    def __init__(self, *objs: Record, aliases: dict[str, Record] | None = None) -> None: ...
    def __getattr__(self, name: str) -> Any: ...
    @overload
    def __getitem__(self, key: Literal["metadata", "pids", "access"]) -> _JSON: ...
    @overload
    def __getitem__(self, key: str) -> Any: ...
    @overload
    def get(self, key: Literal["metadata", "pids", "access"], default: None = None) -> _JSON | None: ...
    @overload
    def get(self, key: str, default: Any = None) -> Any: ...

def verify_token(identity: Identity) -> None: ...
def simple_deepcopy(
    data: bool | dict[str, Any] | float | int | list[dict[str, Any] | float | str] | str | None,
) -> bool | dict[str, Any] | float | int | list[dict[str, Any] | float | str] | str | None: ...
def very_simple_deepcopy(
    data: bool | dict[str, Any] | float | int | list[dict[str, Any] | str] | str | None,
) -> bool | dict[str, Any] | float | int | list[dict[str, Any] | str] | str | None: ...
