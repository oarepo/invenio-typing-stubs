# Written by rpte-stubs. Put changes into stubs.toml, not here. 2a1782f0725a5403
from typing import Any
from uuid import UUID

from flask_babel.speaklater import LazyString
from flask_principal import PermissionDenied as PermissionDenied
from invenio_i18n import lazy_gettext as _
from invenio_rdm_records.records.api import RDMRecord
from invenio_rdm_records.records.systemfields.deletion_status import RecordDeletionStatusEnum
from invenio_records_resources.services.records.results import RecordItem

class RDMRecordsException(Exception): ...

class GrantExistsError(RDMRecordsException):
    description: LazyString

class RecordDeletedException(RDMRecordsException):
    record: RDMRecord
    result_item: RecordItem

    def __init__(self, record: RDMRecord, result_item: RecordItem | None = None) -> None: ...

class DeletionStatusException(RDMRecordsException):
    expected_status: RDMRecord | RecordDeletionStatusEnum
    record: RDMRecord | RecordDeletionStatusEnum

    def __init__(
        self, record: RDMRecord | RecordDeletionStatusEnum, expected_status: RDMRecord | RecordDeletionStatusEnum
    ) -> None: ...

class EmbargoNotLiftedError(RDMRecordsException):
    record_id: str

    def __init__(self, record_id: str) -> None: ...
    @property
    def description(self) -> LazyString: ...

class ReviewException(RDMRecordsException): ...

class ReviewNotFoundError(ReviewException):
    description: LazyString

class ReviewStateError(ReviewException): ...
class ReviewExistsError(ReviewException): ...
class CommunitySubmissionException(Exception): ...

class CommunityAlreadyExists(CommunitySubmissionException):
    description: LazyString

class CommunityInclusionException(Exception): ...

class InvalidAccessRestrictions(CommunityInclusionException):
    description: LazyString

class OpenRequestAlreadyExists(CommunitySubmissionException):
    request_id: str

    def __init__(self, request_id: str) -> None: ...
    @property
    def description(self) -> LazyString: ...

class ValidationErrorWithMessageAsList(Exception):
    messages: list[dict[str, Any]]

    def __init__(self, message: list[dict[str, Any]]) -> None: ...

class RecordCommunityMissing(Exception):
    record_id: UUID
    community_id: str

    def __init__(self, record_id: UUID, community_id: str) -> None: ...
    @property
    def description(self) -> LazyString: ...

class InvalidCommunityVisibility(Exception):
    reason: LazyString

    def __init__(self, reason: LazyString) -> None: ...
    @property
    def description(self) -> LazyString: ...

class AccessRequestException(RDMRecordsException): ...

class AccessRequestExistsError(AccessRequestException):
    request_id: str

    def __init__(self, request_id: str) -> None: ...
    @property
    def description(self) -> LazyString: ...

class RecordSubmissionClosedCommunityError(PermissionDenied):
    description: LazyString

class CommunityRequiredError(Exception):
    description: LazyString

class CannotRemoveCommunityError(Exception):
    description: LazyString

class IdentifierShapeException(ValueError):
    identifier: str
    expected_shape: str

    def __init__(self, identifier: str, expected_shape: str) -> None: ...
    @property
    def description(self) -> LazyString: ...
