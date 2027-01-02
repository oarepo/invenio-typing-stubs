# Written by rpte-stubs. Put changes into stubs.toml, not here. d5869f05bd567400
from collections.abc import Mapping
from typing import Any

from invenio_drafts_resources.services.records.schema import ParentSchema as ParentSchema
from invenio_i18n import lazy_gettext as _
from invenio_requests.services.schemas import GenericRequestSchema as GenericRequestSchema
from marshmallow import pre_load
from marshmallow.fields import Boolean, Dict, Nested
from marshmallow_utils.fields import NestedAttribute as NestedAttribute, SanitizedUnicode as SanitizedUnicode
from marshmallow_utils.permissions import FieldPermissionsMixin as FieldPermissionsMixin

from ..pids import PIDSchema as PIDSchema
from ..review import CleanReviewMixin as CleanReviewMixin
from .access import ParentAccessSchema as ParentAccessSchema
from .communities import CommunitiesSchema as CommunitiesSchema

def validate_scheme(scheme: str) -> None: ...

class RDMParentSchema(ParentSchema, FieldPermissionsMixin, CleanReviewMixin):
    field_dump_permissions: Mapping[str, str]
    access: Nested
    review: Nested
    communities: NestedAttribute
    pids: Dict
    is_verified: Boolean

    @pre_load
    def clean(self, data: dict[str, Any], **kwargs: Any) -> dict[str, Any]: ...

__all__ = ("RDMParentSchema",)
