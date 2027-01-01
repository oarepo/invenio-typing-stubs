# Written by rpte-stubs. Put changes into stubs.toml, not here. 5c771593a1d0beea
from collections.abc import Callable
from datetime import datetime

class DOIFileFetchError(Exception): ...

def invenio_user_agent(default: str = "Invenio") -> str: ...
def fetch_doi_file(
    doi: str, select_func: Callable[[dict[str, str]], bool], since: datetime | None = None
) -> bytes | None: ...
