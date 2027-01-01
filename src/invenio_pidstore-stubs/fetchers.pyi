# Written by rpte-stubs. Put changes into stubs.toml, not here. 31282479d762bf96
from collections import namedtuple
from typing import Any
from uuid import UUID

FetchedPID = namedtuple("FetchedPID", ["provider", "pid_type", "pid_value"])

def recid_fetcher_v2(record_uuid: UUID, data: dict[str, str]) -> FetchedPID: ...
def recid_fetcher(record_uuid: str | UUID, data: dict[str, Any]) -> FetchedPID: ...
