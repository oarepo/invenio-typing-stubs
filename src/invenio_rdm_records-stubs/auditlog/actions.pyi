# Written by rpte-stubs. Put changes into stubs.toml, not here. 78f4a0ebcbc24d23
from collections.abc import Mapping

import marshmallow as ma
from flask_babel.speaklater import LazyString
from invenio_drafts_resources.auditlog.actions import BaseAuditLog
from invenio_drafts_resources.auditlog.context import RequestContext, UserContext
from marshmallow.fields import Field, String

from .context import FileContext, LogChangesContext, ResourceDataContext

class ParentBaseAuditLog(BaseAuditLog):
    resource_type: str
    context: list[RequestContext | UserContext | LogChangesContext | ResourceDataContext]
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
    context: list[RequestContext | UserContext | FileContext]
    id: str
    message_template: LazyString
    metadata_schema: Mapping[str, Field]

class FileDeleteAuditLog(FileCreateAuditLog):
    id: str
    message_template: LazyString
