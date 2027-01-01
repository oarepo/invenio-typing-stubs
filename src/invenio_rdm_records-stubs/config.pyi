# Written by rpte-stubs. Put changes into stubs.toml, not here. e58da7736dd542d7
from collections.abc import Callable
from datetime import timedelta
from re import Match
from typing import Any

from flask_babel.speaklater import LazyString
from invenio_rdm_records.services.communities.moderation import UserModerationHandler as _UserModerationHandler
from invenio_rdm_records.services.components.pids import validate_optional_doi
from invenio_rdm_records.services.components.verified import UserModerationHandler
from invenio_rdm_records.services.pids.providers.crossref import CrossrefPIDProvider
from invenio_rdm_records.services.pids.providers.datacite import DataCitePIDProvider
from invenio_rdm_records.services.pids.providers.external import ExternalPIDProvider
from invenio_rdm_records.services.pids.providers.oai import OAIPIDProvider
from invenio_rdm_records.services.request_policies import BasePolicy
from invenio_rdm_records.services.review.policy import NewRecordVersionReviewPolicy
from invenio_records_resources.services.custom_fields.base import BaseCF
from invenio_records_resources.services.files.extractors.zip import ZipExtractor

from . import tokens
from .requests.community_inclusion import CommunityInclusion
from .requests.community_submission import CommunitySubmission
from .services.config import lock_edit_published_files
from .services.permissions import RDMRecordPermissionPolicy
from .services.request_policies import (
    FileModificationAdminPolicy,
    FileModificationPolicyEvaluator,
    GracePeriodPolicy,
    QuotaIncreasePolicyEvaluator,
    RDMRecordDeletionPolicy,
    RequestDeletionPolicy,
)

RDM_RECORDS_USER_FIXTURE_PASSWORDS: dict[str, None]
RDM_RECORDS_UI_EDIT_URL: str
RDM_ARCHIVE_DOWNLOAD_ENABLED: bool
RDM_STATS_EXCLUDE_PREVIEW_FILE_DOWNLOAD_EVENTS: bool
THEME_SITEURL: str

def always_valid(identifier: str) -> bool: ...

RDM_RECORDS_PERSONORG_SCHEMES: dict[str, dict[str, Callable[[str], bool | Match[str] | None] | LazyString | str]]
RDM_RECORDS_IDENTIFIERS_SCHEMES: dict[str, dict[str, Callable[[str], bool | Match[str] | None] | LazyString | str]]
RDM_RECORDS_RELATED_IDENTIFIERS_SCHEMES: dict[
    str, dict[str, Callable[[str], bool | Match[str] | None] | LazyString | str]
]
RDM_RECORDS_LOCATION_SCHEMES: dict[str, dict[str, Callable[[str], bool | Match[str] | None] | LazyString]]

RDM_PERMISSION_POLICY = RDMRecordPermissionPolicy

RDM_RECORDS_REVIEWS: list[str]

RDM_COMMUNITY_SUBMISSION_REQUEST_CLS = CommunitySubmission
RDM_NEW_RECORD_VERSION_REVIEW_POLICY = NewRecordVersionReviewPolicy

RDM_ALLOW_METADATA_ONLY_RECORDS: bool
RDM_DEFAULT_FILES_ENABLED: bool
RDM_ALLOW_RESTRICTED_RECORDS: bool

RDM_RECORD_DELETION_POLICY = RDMRecordDeletionPolicy

RDM_IMMEDIATE_RECORD_DELETION_ENABLED: bool
RDM_IMMEDIATE_RECORD_DELETION_POLICIES: list[GracePeriodPolicy]
RDM_IMMEDIATE_RECORD_DELETION_CHECKLIST: list[dict[str, LazyString | str]]
RDM_REQUEST_RECORD_DELETION_ENABLED: bool
RDM_REQUEST_RECORD_DELETION_POLICIES: list[RequestDeletionPolicy]
RDM_REQUEST_RECORD_DELETION_CHECKLIST: list[dict[str, LazyString | str]]

RDM_FILE_MODIFICATION_POLICY = FileModificationPolicyEvaluator

RDM_IMMEDIATE_FILE_MODIFICATION_ENABLED: bool
RDM_IMMEDIATE_FILE_MODIFICATION_POLICIES: list[FileModificationAdminPolicy]
RDM_FILE_MODIFICATION_PERIOD: timedelta

RDM_QUOTA_INCREASE_POLICY = QuotaIncreasePolicyEvaluator

RDM_IMMEDIATE_QUOTA_INCREASE_ENABLED: bool
RDM_IMMEDIATE_QUOTA_INCREASE_POLICIES: list[BasePolicy]
RDM_COMMUNITY_REQUIRED_TO_PUBLISH: bool

RDM_COMMUNITY_INCLUSION_REQUEST_CLS = CommunityInclusion

RDM_ALLOW_OWNERS_REMOVE_COMMUNITY_FROM_RECORD: bool
RDM_FACETS: dict[str, dict[str, Any]]
RDM_SEARCH_SORT_BY_VERIFIED: bool
RDM_SORT_OPTIONS: dict[str, dict[str, Any]]
RDM_SEARCH: dict[str, Any]
RDM_SEARCH_DRAFTS: dict[str, list[str]]
RDM_SEARCH_VERSIONING: dict[str, Any]
RDM_OAI_PMH_FACETS: dict[str, dict[str, Any]]
RDM_OAI_PMH_SORT_OPTIONS: dict[str, dict[str, Any]]
RDM_OAI_PMH_SEARCH: dict[str, list[str]]
RDM_PERSISTENT_IDENTIFIER_PROVIDERS: list[
    CrossrefPIDProvider | DataCitePIDProvider | ExternalPIDProvider | OAIPIDProvider
]
RDM_PERSISTENT_IDENTIFIERS: dict[str, dict[str, Any]]
RDM_PARENT_PERSISTENT_IDENTIFIER_PROVIDERS: list[DataCitePIDProvider]
RDM_PARENT_PERSISTENT_IDENTIFIERS: dict[str, dict[str, Any]]
RDM_ALLOW_EXTERNAL_DOI_VERSIONING: bool

RDM_OPTIONAL_DOI_VALIDATOR = validate_optional_doi

DATACITE_ENABLED: bool
DATACITE_USERNAME: str
DATACITE_PASSWORD: str
DATACITE_PREFIX: str
DATACITE_ADDITIONAL_PREFIXES: list[str]
DATACITE_TEST_MODE: bool
DATACITE_FORMAT: str
DATACITE_DATACENTER_SYMBOL: str
CROSSREF_ENABLED: bool
CROSSREF_USERNAME: str
CROSSREF_PASSWORD: str
CROSSREF_PREFIX: str
CROSSREF_ADDITIONAL_PREFIXES: list[str]
CROSSREF_DEPOSITOR: str
CROSSREF_EMAIL: str
CROSSREF_REGISTRANT: str
CROSSREF_TEST_MODE: bool
CROSSREF_FORMAT: str
RDM_NAMESPACES: dict[str, str]
RDM_CUSTOM_FIELDS: list[BaseCF]
RDM_CUSTOM_FIELDS_UI: list[dict[str, Any]]
RDM_RESOURCE_ACCESS_TOKENS_ENABLED: bool
RDM_RESOURCE_ACCESS_TOKENS_JWT_LIFETIME: timedelta
RDM_RESOURCE_ACCESS_TOKENS_WHITELISTED_JWT_ALGORITHMS: list[str]
RDM_RESOURCE_ACCESS_TOKEN_REQUEST_ARG: str

RDM_RESOURCE_ACCESS_TOKENS_SUBJECT_SCHEMA = tokens.resource_access.SubjectSchema
RDM_LOCK_EDIT_PUBLISHED_FILES = lock_edit_published_files

RDM_CONTENT_MODERATION_HANDLERS: list[UserModerationHandler]
RDM_COMMUNITY_CONTENT_MODERATION_HANDLERS: list[_UserModerationHandler]
RDM_USER_MODERATION_ENABLED: bool
RDM_RECORDS_MAX_FILES_COUNT: int
RDM_RECORDS_MAX_MEDIA_FILES_COUNT: int
RDM_MEDIA_FILES_DEFAULT_QUOTA_SIZE: int
RDM_MEDIA_FILES_DEFAULT_MAX_FILE_SIZE: int
RDM_FILES_DEFAULT_QUOTA_SIZE: int
RDM_FILES_DEFAULT_MAX_FILE_SIZE: int
RDM_FILES_DEFAULT_MAX_ADDITIONAL_QUOTA_SIZE: int
RDM_DATACITE_FUNDER_IDENTIFIERS_PRIORITY: tuple[str, str, str, str, str]
RDM_DATACITE_DUMP_OPENAIRE_ACCESS_RIGHTS: bool
RDM_IIIF_MANIFEST_FORMATS: list[str]
IIIF_TILES_GENERATION_ENABLED: bool
IIIF_TILES_VALID_EXTENSIONS: list[str]
IIIF_TILES_STORAGE_BASE_PATH: str
IIIF_TILES_CONVERTER_PARAMS: dict[str, int | str]
RDM_RECORDS_RESTRICTION_GRACE_PERIOD: timedelta
RDM_RECORDS_ALLOW_RESTRICTION_AFTER_GRACE_PERIOD: bool
RDM_RECORDS_REQUIRE_SECRET_LINKS_EXPIRATION: bool
RDM_RECORDS_CONTAINER_EXTENSIONS: list[str]
RDM_RECORD_FILE_EXTRACTORS: list[ZipExtractor]
NOTIFICATIONS_SHOW_EMOJIS: bool
