# Written by rpte-stubs. Put changes into stubs.toml, not here. 6972f7268307ca8e
from invenio_audit_logs.records.models import AuditLog as _AuditLog
from invenio_audit_logs.records.systemfields.action import ActionField
from invenio_records.dumpers import SearchDumper
from invenio_records.systemfields import DictField, ModelField
from invenio_records_resources.records.api import Record
from invenio_records_resources.records.systemfields import IndexField

class AuditLog(Record):
    model_cls: type[_AuditLog]
    dumper: SearchDumper
    index: IndexField
    id: ModelField
    created: ModelField
    action: ActionField
    user_id: ModelField
    user: DictField
    resource_type: ModelField
    resource: DictField
    metadata: DictField
