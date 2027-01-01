# Written by rpte-stubs. Put changes into stubs.toml, not here. ae0ed7f19780459a
from typing import Any

class LogChangesContext(object):
    def __call__(self, data: dict[str, Any], **kwargs: Any) -> None: ...

class ResourceDataContext(object):
    def __call__(self, data: dict[str, Any], **kwargs: Any) -> None: ...

class FileContext(object):
    def __call__(self, data: dict[str, Any], **kwargs: Any) -> None: ...
