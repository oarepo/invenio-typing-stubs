# Written by rpte-stubs. Put changes into stubs.toml, not here. d25c8e8bc679c1ef
from uuid import UUID

from flask.wrappers import Response

def read_file(pid_value: UUID, file_key: str) -> Response: ...
