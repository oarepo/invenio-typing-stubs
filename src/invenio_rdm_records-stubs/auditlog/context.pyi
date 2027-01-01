# Written by rpte-stubs. Put changes into stubs.toml, not here. 040c99d9cd726ffc
from typing import Any

from invenio_rdm_records.records.api import RDMDraft as RDMDraft
from invenio_records.dictutils import dict_set as dict_set

class LogChangesContext(object):
    def __call__(self, data: dict[str, Any], **kwargs: Any) -> None: ...

class ResourceDataContext(object):
    def __call__(self, data: dict[str, Any], **kwargs: Any) -> None: ...

class FileContext(object):
    def __call__(self, data: dict[str, Any], **kwargs: Any) -> None: ...
