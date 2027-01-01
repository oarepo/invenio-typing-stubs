# Written by rpte-stubs. Put changes into stubs.toml, not here. cb7df8d37eee8de0
from typing import Any

from flask.app import Flask
from invenio_pidstore.models import PersistentIdentifier, PIDStatus as PIDStatus
from invenio_rdm_records.records.api import RDMDraft, RDMRecord

from .base import PIDProvider as PIDProvider

class OAIPIDProvider(PIDProvider):
    name: str

    def __init__(self, name: str, **kwargs: Any) -> None: ...
    def generate_id(self, record: RDMDraft, **kwargs: Any) -> str: ...
    @classmethod
    def is_enabled(cls, app: Flask) -> bool: ...
    def reserve(self, pid: PersistentIdentifier, record: RDMRecord, **kwargs: Any) -> bool: ...
