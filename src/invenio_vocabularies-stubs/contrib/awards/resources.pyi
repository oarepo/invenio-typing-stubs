# Written by rpte-stubs. Put changes into stubs.toml, not here. 8a38e14768cb8cf4
from invenio_records_resources.resources.records.config import RecordResourceConfig
from invenio_records_resources.resources.records.resource import RecordResource

from .awards import record_type as record_type

AwardsResourceConfig: type[RecordResourceConfig]
AwardsResource: type[RecordResource]
