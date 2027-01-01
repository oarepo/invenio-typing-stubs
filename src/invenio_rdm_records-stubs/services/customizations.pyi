# Written by rpte-stubs. Put changes into stubs.toml, not here. a0c8bab52357ea27
from collections.abc import Callable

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

class FromConfigRequiredPIDs:
    pids_key: str

    def __init__(self, pids_key: str | None = None) -> None: ...
    def __get__(
        self, obj: RDMRecordServiceConfig, objtype: type[RDMRecordServiceConfig] | None = None
    ) -> list[str]: ...

class FromConfigConditionalPIDs:
    pids_key: str

    def __init__(self, pids_key: str | None = None) -> None: ...
    def __get__(
        self, obj: RDMRecordServiceConfig, objtype: type[RDMRecordServiceConfig] | None = None
    ) -> dict[str, Callable[[RDMRecord], bool]]: ...
