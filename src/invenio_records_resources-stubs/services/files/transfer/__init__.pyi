# Written by rpte-stubs. Put changes into stubs.toml, not here. f0cb7b85dd38016f
from .base import Transfer, TransferStatus
from .constants import FETCH_TRANSFER_TYPE, LOCAL_TRANSFER_TYPE, MULTIPART_TRANSFER_TYPE, REMOTE_TRANSFER_TYPE
from .providers.fetch import FetchTransfer
from .providers.local import LocalTransfer
from .providers.multipart import MultipartTransfer
from .providers.remote import RemoteTransfer

__all__ = (
    "Transfer",
    "FETCH_TRANSFER_TYPE",
    "LOCAL_TRANSFER_TYPE",
    "MULTIPART_TRANSFER_TYPE",
    "REMOTE_TRANSFER_TYPE",
    "TransferStatus",
    "FetchTransfer",
    "LocalTransfer",
    "MultipartTransfer",
    "RemoteTransfer",
)
