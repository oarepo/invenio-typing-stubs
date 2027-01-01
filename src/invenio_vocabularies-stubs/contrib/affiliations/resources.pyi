# Written by rpte-stubs. Put changes into stubs.toml, not here. 9a4ddd3513c9baf2
from invenio_records_resources.resources.records.config import RecordResourceConfig
from invenio_records_resources.resources.records.resource import RecordResource

from .affiliations import record_type as record_type

AffiliationsResourceConfig: type[RecordResourceConfig] | None
AffiliationsResource: type[RecordResource] | None
