# Written by rpte-stubs. Put changes into stubs.toml, not here. 46c2e2054425ed6b
from collections.abc import Mapping
from typing import Any

import marshmallow as ma
from flask_babel.speaklater import LazyString
from invenio_audit_logs.services.schema import ResourceSchema as ResourceSchema
from invenio_drafts_resources.auditlog.actions import BaseAuditLog as BaseAuditLog
from invenio_i18n import lazy_gettext as _
from invenio_rdm_records.services.schemas.parent.access import (
    AccessSettingsSchema as AccessSettingsSchema,
    Grant as Grant,
)
from marshmallow.fields import Field, String

from .context import (
    FileContext as FileContext,
    LogChangesContext as LogChangesContext,
    ResourceDataContext as ResourceDataContext,
)

class ParentBaseAuditLog(BaseAuditLog):
    resource_type: str
    context: list[Any]
    metadata_schema: Mapping[str, Field]

class RDMRecordGrantAuditLog(ParentBaseAuditLog):
    id: str
    message_template: LazyString
    metadata_schema: Mapping[str, Field]

class RDMDraftGrantAuditLog(RDMRecordGrantAuditLog):
    id: str
    message_template: LazyString

class SecretLinkAuditLogSchema(ma.Schema):
    class Meta:
        unknown: str

    id: String
    permission: String

class RDMRecordSecretLinkAuditLog(ParentBaseAuditLog):
    id: str
    message_template: LazyString
    metadata_schema: Mapping[str, Field]

class RDMDraftSecretLinkAuditLog(RDMRecordSecretLinkAuditLog):
    id: str
    message_template: LazyString

class RDMRecordAccessSettingsAuditLog(ParentBaseAuditLog):
    id: str
    message_template: LazyString
    metadata_schema: Mapping[str, Field]

class RDMDraftAccessSettingsAuditLog(RDMRecordAccessSettingsAuditLog):
    id: str
    message_template: LazyString

class FileCreateAuditLog(BaseAuditLog):
    resource_type: str
    context: list[Any]
    id: str
    message_template: LazyString
    metadata_schema: Mapping[str, Field]

class FileDeleteAuditLog(FileCreateAuditLog):
    id: str
    message_template: LazyString
