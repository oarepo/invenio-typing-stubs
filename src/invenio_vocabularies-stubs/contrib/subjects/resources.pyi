# Written by rpte-stubs. Put changes into stubs.toml, not here. e438979ca06ff41b
from invenio_records_resources.resources.records.config import RecordResourceConfig
from invenio_records_resources.resources.records.resource import RecordResource

from .subjects import record_type as record_type

SubjectsResourceConfig: type[RecordResourceConfig]
SubjectsResource: type[RecordResource]
