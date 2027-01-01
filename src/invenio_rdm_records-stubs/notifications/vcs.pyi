# Written by rpte-stubs. Put changes into stubs.toml, not here. 23935cb2ec6e915c
from collections.abc import Sequence

from invenio_communities.communities.records.api import Community
from invenio_notifications.models import Notification
from invenio_notifications.services.builders import NotificationBuilder
from invenio_notifications.services.filters import RecipientFilter
from invenio_notifications.services.generators.backends import RecipientBackendGenerator
from invenio_notifications.services.generators.context import ContextGenerator
from invenio_notifications.services.generators.recipients import RecipientGenerator
from invenio_rdm_records.services.results import RDMDraftItem, RDMRecordItem
from invenio_requests.records.api import Request
from invenio_vcs.generic_models import GenericRelease, GenericRepository

class RepositoryReleaseNotificationBuilder(NotificationBuilder):
    type: str

    @classmethod
    def build(
        cls, provider: str, generic_repository: GenericRepository, generic_release: GenericRelease
    ) -> Notification: ...

    context: Sequence[ContextGenerator]
    recipients: Sequence[RecipientGenerator]
    recipient_filters: Sequence[RecipientFilter]
    recipient_backends: Sequence[RecipientBackendGenerator]

class RepositoryReleaseSuccessNotificationBuilder(RepositoryReleaseNotificationBuilder):
    type: str

    @classmethod
    def build(
        cls,
        provider: str,
        generic_repository: GenericRepository,
        generic_release: GenericRelease,
        record: RDMRecordItem,
        warnings: list[str],
    ) -> Notification: ...

    context: Sequence[ContextGenerator]

class RepositoryReleaseFailureNotificationBuilder(RepositoryReleaseNotificationBuilder):
    type: str

    @classmethod
    def build(
        cls,
        provider: str,
        generic_repository: GenericRepository,
        generic_release: GenericRelease,
        error_message: str,
        draft: RDMDraftItem | None = None,
    ) -> Notification: ...

    context: Sequence[ContextGenerator]

class RepositoryReleaseCommunityRequiredNotificationBuilder(RepositoryReleaseNotificationBuilder):
    type: str

    @classmethod
    def build(
        cls, provider: str, generic_repository: GenericRepository, generic_release: GenericRelease, draft: RDMDraftItem
    ) -> Notification: ...

    context: Sequence[ContextGenerator]

class RepositoryReleaseCommunitySubmittedNotificationBuilder(RepositoryReleaseNotificationBuilder):
    type: str

    @classmethod
    def build(
        cls,
        provider: str,
        generic_repository: GenericRepository,
        generic_release: GenericRelease,
        request: Request,
        community: Community,
        warnings: list[str],
    ) -> Notification: ...

    context: Sequence[ContextGenerator]
