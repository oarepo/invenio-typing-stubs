# Written by rpte-stubs. Put changes into stubs.toml, not here. bcf6a186ee0b5cdf
from typing import Any

from invenio_drafts_resources.services.records.schema import ParentSchema
from marshmallow import pre_load
from marshmallow.fields import Boolean, Dict, Nested
from marshmallow_utils.fields.nestedattr import NestedAttribute as _NestedAttribute
from marshmallow_utils.permissions import FieldPermissionsMixin

from ..pids import PIDSchema as PIDSchema
from ..review import CleanReviewMixin as CleanReviewMixin
from .access import ParentAccessSchema as ParentAccessSchema
from .communities import CommunitiesSchema as CommunitiesSchema

def validate_scheme(scheme: str) -> None: ...

class RDMParentSchema(ParentSchema, FieldPermissionsMixin, CleanReviewMixin):
    field_dump_permissions: dict[str, str]
    access: Nested
    review: Nested
    communities: _NestedAttribute
    pids: Dict
    is_verified: Boolean

    @pre_load
    def clean(self, data: dict[str, Any], **kwargs: Any) -> dict[str, Any]: ...

__all__ = ("RDMParentSchema",)
