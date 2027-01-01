# Written by rpte-stubs. Put changes into stubs.toml, not here. 8399f0726914f0ff
from typing import Any

from _typeshed import Incomplete
from flask_babel.speaklater import LazyString
from flask_principal import Identity
from invenio_access.permissions import authenticated_user as authenticated_user, system_identity as system_identity
from invenio_access.utils import get_identity as get_identity
from invenio_accounts.models import User
from invenio_db import db as db
from invenio_drafts_resources.resources.records.errors import DraftNotCreatedError as DraftNotCreatedError
from invenio_i18n import lazy_gettext as _
from invenio_notifications.services.uow import NotificationOp as NotificationOp
from invenio_pidstore.errors import PIDDoesNotExistError as PIDDoesNotExistError
from invenio_rdm_records.notifications.vcs import (
    RepositoryReleaseCommunityRequiredNotificationBuilder as RepositoryReleaseCommunityRequiredNotificationBuilder,
    RepositoryReleaseCommunitySubmittedNotificationBuilder as RepositoryReleaseCommunitySubmittedNotificationBuilder,
    RepositoryReleaseFailureNotificationBuilder as RepositoryReleaseFailureNotificationBuilder,
    RepositoryReleaseSuccessNotificationBuilder as RepositoryReleaseSuccessNotificationBuilder,
)
from invenio_rdm_records.records.api import RDMRecord
from invenio_rdm_records.requests.community_submission import CommunitySubmission as CommunitySubmission
from invenio_rdm_records.services.results import RDMDraftItem, RDMRecordItem
from invenio_records_resources.services.uow import UnitOfWork as UnitOfWork
from invenio_vcs.api import VCSRelease
from invenio_vcs.models import Release
from invenio_vcs.providers import RepositoryServiceProvider
from invenio_vocabularies.proxies import current_service as current_vocabularies_service

from ...proxies import current_rdm_records_service as current_rdm_records_service
from ...resources.serializers.ui import UIJSONSerializer as UIJSONSerializer
from ..errors import CommunityRequiredError as CommunityRequiredError, RecordDeletedException as RecordDeletedException
from .metadata import RDMReleaseMetadata as RDMReleaseMetadata
from .utils import retrieve_recid_by_uuid as retrieve_recid_by_uuid

def _get_user_identity(user: dict[str, Any] | User) -> Identity: ...
def _format_error_message(ex: Exception) -> str: ...

class RDMVCSRelease(VCSRelease):
    metadata_cls: type[RDMReleaseMetadata]
    warnings: list[str]

    def __init__(self, release: Release, provider: RepositoryServiceProvider | None = None) -> None: ...
    def add_warning(self, warning: str) -> None: ...
    def build_metadata(
        self,
    ) -> dict[
        str,
        str
        | LazyString
        | dict[str, str]
        | list[dict[str, dict[str, str] | str]]
        | list[dict[str, dict[str, str] | list[dict[str, str]]]]
        | list[dict[str, dict[str, str | LazyString]]]
        | list[dict[str, str]]
        | list[dict[str, dict[str, str]]]
        | Incomplete,
    ]: ...
    def get_custom_fields(self) -> dict[str, str]: ...
    def get_owner(self) -> dict[str, dict[str, str] | list[dict[str, str]]] | None: ...
    def get_license_pid(self) -> dict | None: ...
    def resolve_record(self) -> RDMDraftItem | RDMRecordItem | None: ...
    def _resolve_record_obj(self) -> RDMRecord: ...
    def _upload_files_to_draft(self, identity: Identity, draft: RDMDraftItem, uow: UnitOfWork) -> None: ...
    def publish(self) -> None: ...
    def process_release(self) -> None: ...
    def serialize_record(self) -> str: ...
    @property
    def record_url(self) -> str | None: ...
    @property
    def badge_title(self) -> str | None: ...
    @property
    def badge_value(self) -> str: ...
    def release_published(self) -> None: ...
    def release_failed(self) -> None: ...
    def release_pending(self) -> None: ...
