# Written by rpte-stubs. Put changes into stubs.toml, not here. 24ff5714b29f3f6f
from .ext import InvenioS3
from .storage import S3FSFileStorage, s3fs_storage_factory

__version__: str

__all__ = ("__version__", "InvenioS3", "S3FSFileStorage", "s3fs_storage_factory")
