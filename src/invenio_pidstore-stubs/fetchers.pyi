# Written by rpte-stubs. Put changes into stubs.toml, not here. 6606f729247df5b2
from collections import namedtuple
from typing import Any
from uuid import UUID

from .providers.recordid import RecordIdProvider as RecordIdProvider
from .providers.recordid_v2 import RecordIdProviderV2 as RecordIdProviderV2

FetchedPID = namedtuple("FetchedPID", ["provider", "pid_type", "pid_value"])

def recid_fetcher_v2(record_uuid: UUID, data: dict[str, str]) -> FetchedPID: ...
def recid_fetcher(record_uuid: str | UUID, data: dict[str, Any]) -> FetchedPID: ...
