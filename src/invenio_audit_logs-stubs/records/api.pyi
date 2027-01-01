# Written by rpte-stubs. Put changes into stubs.toml, not here. eac295045a260985
from invenio_audit_logs.records.models import AuditLog as _AuditLog
from invenio_audit_logs.records.systemfields.action import ActionField
from invenio_records.dumpers import SearchDumper as SearchDumper
from invenio_records.systemfields import DictField as DictField, ModelField as ModelField
from invenio_records_resources.records.api import Record as Record
from invenio_records_resources.records.systemfields import IndexField as IndexField

from . import models as models, systemfields as systemfields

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
