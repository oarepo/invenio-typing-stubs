# Written by rpte-stubs. Put changes into stubs.toml, not here. 2a3ca76d236e0a29
from typing import Any

from flask_principal import Identity
from invenio_drafts_resources.records.api import Draft
from invenio_drafts_resources.services.records.service import RecordService
from invenio_records_resources.services.records.components import RelationsComponent as RelationsComponentBase

class RelationsComponent(RelationsComponentBase):
    service: RecordService  # type: ignore

    def read_draft(
        self, identity: Identity, draft: Draft | None = None, errors: list[dict[str, Any]] | None = None
    ) -> None: ...
