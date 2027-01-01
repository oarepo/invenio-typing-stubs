# Written by rpte-stubs. Put changes into stubs.toml, not here. b7947711320dd4c4
from datetime import timedelta
from typing import Any

from invenio_communities.communities.records.systemfields.access import (
    RecordSubmissionPolicyEnum as RecordSubmissionPolicyEnum,
)
from invenio_communities.communities.services import facets as facets
from invenio_communities.permissions import CommunityPermissionPolicy as CommunityPermissionPolicy
from invenio_i18n import lazy_gettext as _
from invenio_records_resources.services.custom_fields.base import BaseCF
from invenio_requests.services.requests import facets as facets_for_requests

COLLECTIONS_PERMISSION_POLICY = CommunityPermissionPolicy

COMMUNITIES_ROUTES: dict[str, str]
COMMUNITIES_FACETS: dict[str, dict[str, Any]]
COMMUNITIES_SUBCOMMUNITIES_FACETS: dict[str, dict[str, Any]]
COMMUNITIES_SORT_OPTIONS: dict[str, dict[str, Any]]
COMMUNITIES_ROLES: list[dict[str, Any]]
COMMUNITIES_SEARCH: dict[str, list[str]]
COMMUNITIES_SEARCH_SORT_BY_VERIFIED: bool
COMMUNITIES_SUBCOMMUNITIES_SEARCH: dict[str, list[str]]
COMMUNITIES_REQUESTS_SEARCH: dict[str, list[str]]
COMMUNITIES_MEMBERS_SEARCH: dict[str, list[str]]
COMMUNITIES_MEMBERS_SORT_OPTIONS: dict[str, dict[str, Any]]
COMMUNITIES_MEMBERS_FACETS: dict[str, dict[str, Any]]
COMMUNITIES_INVITATIONS_SEARCH: dict[str, list[str]]
COMMUNITIES_INVITATIONS_SORT_OPTIONS: dict[str, dict[str, Any]]
COMMUNITIES_INVITATIONS_EXPIRES_IN: timedelta
COMMUNITIES_MEMBERSHIP_REQUESTS_SEARCH: dict[str, list[str]]
COMMUNITIES_MEMBERSHIP_REQUESTS_FACETS: dict[str, dict[str, Any]]
COMMUNITIES_MEMBERSHIP_REQUESTS_EXPIRES_IN: timedelta
COMMUNITIES_MEMBERSHIP_REQUESTS_DEFAULT_ROLE: str
COMMUNITIES_LOGO_MAX_FILE_SIZE: int
COMMUNITIES_NAMESPACES: dict[str, str]
COMMUNITIES_CUSTOM_FIELDS: list[BaseCF]
COMMUNITIES_CUSTOM_FIELDS_UI: list[dict[str, Any]]
COMMUNITIES_ALLOW_RESTRICTED: bool
COMMUNITIES_IDENTITIES_CACHE_TIME: int
COMMUNITIES_IDENTITIES_CACHE_REDIS_URL: str
COMMUNITIES_IDENTITIES_CACHE_HANDLER: str
COMMUNITIES_OAI_SETS_PREFIX: str
COMMUNITIES_ALWAYS_SHOW_CREATE_LINK: bool
COMMUNITIES_ALLOW_MEMBERSHIP_REQUESTS: bool
COMMUNITIES_DEFAULT_RECORD_SUBMISSION_POLICY: RecordSubmissionPolicyEnum
COMMUNITIES_COLLECTIONS_ENABLED: bool
