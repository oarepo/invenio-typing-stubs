# Written by rpte-stubs. Put changes into stubs.toml, not here. e3f4c33535fb0f3d
from uuid import UUID

from flask.wrappers import Response
from invenio_requests.proxies import current_request_files_service as current_request_files_service

def read_file(pid_value: UUID, file_key: str) -> Response: ...
