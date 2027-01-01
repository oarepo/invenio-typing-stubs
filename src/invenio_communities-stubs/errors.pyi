# Written by rpte-stubs. Put changes into stubs.toml, not here. e8a3e78764623202
from uuid import UUID

from invenio_communities.communities.records.api import Community
from invenio_communities.communities.records.systemfields.deletion_status import CommunityDeletionStatusEnum
from invenio_communities.communities.services.results import CommunityItem
from invenio_i18n import gettext as _

from .utils import humanize_byte_size as humanize_byte_size

class CommunityError(Exception): ...

class CommunityFeaturedEntryDoesNotExistError(CommunityError):
    def __init__(self, query_arguments: dict[str, int | UUID]) -> None: ...

class LogoNotFoundError(CommunityError):
    def __init__(self) -> None: ...

class LogoFileNotFoundError(CommunityError):
    def __init__(self) -> None: ...

class LogoSizeLimitError(CommunityError):
    def __init__(self, limit: int, file_size: int) -> None: ...

class OpenRequestsForCommunityDeletionError(CommunityError):
    def __init__(self, requests: int) -> None: ...

class CommunityDeletedError(CommunityError):
    community: Community
    result_item: CommunityItem

    def __init__(self, community: Community, result_item: CommunityItem | None = None) -> None: ...

class DeletionStatusError(CommunityError):
    community: Community
    expected_status: CommunityDeletionStatusEnum

    def __init__(self, community: Community, expected_status: CommunityDeletionStatusEnum) -> None: ...

class SetDefaultCommunityError(CommunityError):
    def __init__(self) -> None: ...
