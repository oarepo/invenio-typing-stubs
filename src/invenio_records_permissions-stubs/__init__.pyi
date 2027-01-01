# Written by rpte-stubs. Put changes into stubs.toml, not here. 483d4ea080544754
from .ext import InvenioRecordsPermissions
from .policies import BasePermissionPolicy, RecordPermissionPolicy

__version__: str

__all__ = ("__version__", "BasePermissionPolicy", "InvenioRecordsPermissions", "RecordPermissionPolicy")
