# Written by rpte-stubs. Put changes into stubs.toml, not here. c92848a846d805d8
from werkzeug.wsgi import LimitedStream

from ..base import Transfer

class LocalTransfer(Transfer):
    transfer_type: str

    def set_file_content(self, stream: LimitedStream, content_length: int) -> None: ...
