# Written by rpte-stubs. Put changes into stubs.toml, not here. e08347464b94a7f5
from werkzeug.wsgi import LimitedStream

from ....errors import TransferException as TransferException
from ..base import Transfer as Transfer
from ..constants import LOCAL_TRANSFER_TYPE as LOCAL_TRANSFER_TYPE

class LocalTransfer(Transfer):
    transfer_type: str

    def set_file_content(self, stream: LimitedStream, content_length: int) -> None: ...
