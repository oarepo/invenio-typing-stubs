# Written by rpte-stubs. Put changes into stubs.toml, not here. 455aeae1fe4f10c9
from collections.abc import Callable
from typing import Any

from invenio_rdm_records.records.api import RDMRecord
from invenio_rdm_records.services.config import RDMRecordServiceConfig
from invenio_rdm_records.services.pids.providers.oai import OAIPIDProvider

class FromConfigPIDsProviders:
    pids_key: str
    providers_key: str

    def __init__(self, pids_key: str | None = None, providers_key: str | None = None) -> None: ...
    def __get__(
        self, obj: RDMRecordServiceConfig, objtype: type[RDMRecordServiceConfig] | None = None
    ) -> dict[str, dict[str, OAIPIDProvider | str]]: ...
    def __new__(cls, pids_key: str | None = None, providers_key: str | None = None) -> dict[str, dict[str, Any]]: ...

class FromConfigRequiredPIDs:
    pids_key: str

    def __init__(self, pids_key: str | None = None) -> None: ...
    def __get__(
        self, obj: RDMRecordServiceConfig, objtype: type[RDMRecordServiceConfig] | None = None
    ) -> list[str]: ...
    def __new__(cls, pids_key: str | None = None) -> list[str]: ...

class FromConfigConditionalPIDs:
    pids_key: str

    def __init__(self, pids_key: str | None = None) -> None: ...
    def __get__(
        self, obj: RDMRecordServiceConfig, objtype: type[RDMRecordServiceConfig] | None = None
    ) -> dict[str, Callable[[RDMRecord], bool]]: ...
    def __new__(cls, pids_key: str | None = None) -> dict[str, Callable[..., bool]]: ...
