# Written by rpte-stubs. Put changes into stubs.toml, not here. e4976f35bbb9eb9a
from invenio_records_resources.resources.records.config import RecordResourceConfig
from invenio_records_resources.resources.records.resource import RecordResource

from .funders import record_type as record_type

FundersResourceConfig: type[RecordResourceConfig]
FundersResource: type[RecordResource]
