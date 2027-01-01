# Written by rpte-stubs. Put changes into stubs.toml, not here. cbbe4a7c32251494
from collections.abc import Callable, Iterable
from typing import Any

import invenio_communities.notifications.builders as community_notifications
from _typeshed import Incomplete
from flask_principal import Denial as Denial
from flask_resources import HTTPJSONException as HTTPJSONException, create_error_handler as create_error_handler
from flask_sqlalchemy.model import Model
from invenio_access.permissions import any_user as any_user
from invenio_administration.permissions import administration_permission as administration_permission
from invenio_app_rdm import __version__ as __version__
from invenio_communities.communities.resources.config import community_error_handlers as community_error_handlers
from invenio_communities.notifications.builders import (
    CommunityInvitationAcceptNotificationBuilder as CommunityInvitationAcceptNotificationBuilder,
    CommunityInvitationCancelNotificationBuilder as CommunityInvitationCancelNotificationBuilder,
    CommunityInvitationDeclineNotificationBuilder as CommunityInvitationDeclineNotificationBuilder,
    CommunityInvitationExpireNotificationBuilder as CommunityInvitationExpireNotificationBuilder,
    CommunityInvitationSubmittedNotificationBuilder as CommunityInvitationSubmittedNotificationBuilder,
    CommunityMembershipRequestAcceptedNotificationBuilder as CommunityMembershipRequestAcceptedNotificationBuilder,
    CommunityMembershipRequestCancelledNotificationBuilder as CommunityMembershipRequestCancelledNotificationBuilder,
    CommunityMembershipRequestDeclinedNotificationBuilder as CommunityMembershipRequestDeclinedNotificationBuilder,
    CommunityMembershipRequestExpiredNotificationBuilder as CommunityMembershipRequestExpiredNotificationBuilder,
    CommunityMembershipRequestSubmittedNotificationBuilder as CommunityMembershipRequestSubmittedNotificationBuilder,
)
from invenio_notifications.backends import EmailNotificationBackend as EmailNotificationBackend
from invenio_notifications.services.builders import NotificationBuilder
from invenio_rdm_records.config import RDM_FILES_DEFAULT_QUOTA_SIZE as RDM_FILES_DEFAULT_QUOTA_SIZE
from invenio_rdm_records.notifications.builders import (
    CommunityInclusionAcceptNotificationBuilder as CommunityInclusionAcceptNotificationBuilder,
    CommunityInclusionCancelNotificationBuilder as CommunityInclusionCancelNotificationBuilder,
    CommunityInclusionDeclineNotificationBuilder as CommunityInclusionDeclineNotificationBuilder,
    CommunityInclusionExpireNotificationBuilder as CommunityInclusionExpireNotificationBuilder,
    CommunityInclusionSubmittedNotificationBuilder as CommunityInclusionSubmittedNotificationBuilder,
    GrantUserAccessNotificationBuilder as GrantUserAccessNotificationBuilder,
    GuestAccessRequestAcceptNotificationBuilder as GuestAccessRequestAcceptNotificationBuilder,
    GuestAccessRequestCancelNotificationBuilder as GuestAccessRequestCancelNotificationBuilder,
    GuestAccessRequestDeclineNotificationBuilder as GuestAccessRequestDeclineNotificationBuilder,
    GuestAccessRequestSubmitNotificationBuilder as GuestAccessRequestSubmitNotificationBuilder,
    GuestAccessRequestSubmittedNotificationBuilder as GuestAccessRequestSubmittedNotificationBuilder,
    GuestAccessRequestTokenCreateNotificationBuilder as GuestAccessRequestTokenCreateNotificationBuilder,
    RecordDeletionAcceptNotificationBuilder as RecordDeletionAcceptNotificationBuilder,
    RecordDeletionDeclineNotificationBuilder as RecordDeletionDeclineNotificationBuilder,
    UserAccessRequestAcceptNotificationBuilder as UserAccessRequestAcceptNotificationBuilder,
    UserAccessRequestCancelNotificationBuilder as UserAccessRequestCancelNotificationBuilder,
    UserAccessRequestDeclineNotificationBuilder as UserAccessRequestDeclineNotificationBuilder,
    UserAccessRequestSubmitNotificationBuilder as UserAccessRequestSubmitNotificationBuilder,
)
from invenio_rdm_records.proxies import current_rdm_records_service as current_rdm_records_service
from invenio_rdm_records.requests.entity_resolvers import (
    EmailResolver as EmailResolver,
    RDMRecordServiceResultResolver as RDMRecordServiceResultResolver,
)
from invenio_rdm_records.requests.subcommunities import (
    RDMSubCommunityInvitationRequest as RDMSubCommunityInvitationRequest,
    RDMSubCommunityRequest as RDMSubCommunityRequest,
)
from invenio_rdm_records.resources.stats.event_builders import build_record_unique_id as build_record_unique_id
from invenio_rdm_records.services.communities.components import CommunityServiceComponents as CommunityServiceComponents
from invenio_rdm_records.services.errors import (
    InvalidAccessRestrictions as InvalidAccessRestrictions,
    InvalidCommunityVisibility as InvalidCommunityVisibility,
)
from invenio_rdm_records.services.permissions import RDMRequestsPermissionPolicy as RDMRequestsPermissionPolicy
from invenio_rdm_records.services.stats import permissions_policy_lookup_factory as permissions_policy_lookup_factory
from invenio_rdm_records.services.tasks import StatsRDMReindexTask as StatsRDMReindexTask
from invenio_records_resources.references.entity_resolvers import ServiceResultResolver as ServiceResultResolver
from invenio_records_resources.services.records.components.base import ServiceComponent
from invenio_records_resources.services.records.results import RecordItem
from invenio_requests.errors import CannotExecuteActionError, NoSuchActionError, RequestLockedError
from invenio_requests.notifications.builders import (
    CommentRequestEventCreateNotificationBuilder as CommentRequestEventCreateNotificationBuilder,
    CommentRequestEventReplyNotificationBuilder as CommentRequestEventReplyNotificationBuilder,
)
from invenio_requests.resources.requests.config import request_error_handlers as request_error_handlers
from invenio_requests.services.requests import facets as facets
from invenio_stats.aggregations import StatAggregator as StatAggregator
from invenio_stats.contrib.event_builders import build_file_unique_id as build_file_unique_id
from invenio_stats.processors import (
    EventsIndexer as EventsIndexer,
    anonymize_user as anonymize_user,
    filter_robots as filter_robots,
    flag_machines as flag_machines,
)
from invenio_stats.queries import TermsQuery as TermsQuery
from invenio_stats.tasks import StatsAggregationTask as StatsAggregationTask, StatsEventTask as StatsEventTask
from invenio_vocabularies.config import (
    VOCABULARIES_DATASTREAM_READERS as VOCABULARIES_DATASTREAM_READERS,
    VOCABULARIES_DATASTREAM_TRANSFORMERS as VOCABULARIES_DATASTREAM_TRANSFORMERS,
    VOCABULARIES_DATASTREAM_WRITERS as VOCABULARIES_DATASTREAM_WRITERS,
)
from invenio_vocabularies.contrib.affiliations.datastreams import (
    VOCABULARIES_DATASTREAM_READERS as AFFILIATIONS_READERS,
    VOCABULARIES_DATASTREAM_TRANSFORMERS as AFFILIATIONS_TRANSFORMERS,
    VOCABULARIES_DATASTREAM_WRITERS as AFFILIATIONS_WRITERS,
)
from invenio_vocabularies.contrib.awards.datastreams import (
    VOCABULARIES_DATASTREAM_READERS as AWARDS_READERS,
    VOCABULARIES_DATASTREAM_TRANSFORMERS as AWARDS_TRANSFORMERS,
    VOCABULARIES_DATASTREAM_WRITERS as AWARDS_WRITERS,
)
from invenio_vocabularies.contrib.common.openaire.datastreams import (
    VOCABULARIES_DATASTREAM_READERS as COMMON_OPENAIRE_READERS,
    VOCABULARIES_DATASTREAM_TRANSFORMERS as COMMON_OPENAIRE_TRANSFORMERS,
    VOCABULARIES_DATASTREAM_WRITERS as COMMON_OPENAIRE_WRITERS,
)
from invenio_vocabularies.contrib.common.ror.datastreams import (
    VOCABULARIES_DATASTREAM_READERS as COMMON_ROR_READERS,
    VOCABULARIES_DATASTREAM_TRANSFORMERS as COMMON_ROR_TRANSFORMERS,
    VOCABULARIES_DATASTREAM_WRITERS as COMMON_ROR_WRITERS,
)
from invenio_vocabularies.contrib.funders.datastreams import (
    VOCABULARIES_DATASTREAM_READERS as FUNDERS_READERS,
    VOCABULARIES_DATASTREAM_TRANSFORMERS as FUNDERS_TRANSFORMERS,
    VOCABULARIES_DATASTREAM_WRITERS as FUNDERS_WRITERS,
)
from invenio_vocabularies.contrib.names.datastreams import (
    VOCABULARIES_DATASTREAM_READERS as NAMES_READERS,
    VOCABULARIES_DATASTREAM_TRANSFORMERS as NAMES_TRANSFORMERS,
    VOCABULARIES_DATASTREAM_WRITERS as NAMES_WRITERS,
)
from invenio_vocabularies.contrib.subjects.datastreams import (
    VOCABULARIES_DATASTREAM_READERS as SUBJECTS_READERS,
    VOCABULARIES_DATASTREAM_TRANSFORMERS as SUBJECTS_TRANSFORMERS,
    VOCABULARIES_DATASTREAM_WRITERS as SUBJECTS_WRITERS,
)
from werkzeug.local import LocalProxy
from werkzeug.wrappers.response import Response

from .communities_ui.sitemap import SitemapSectionOfCommunities as SitemapSectionOfCommunities
from .records_ui.sitemap import SitemapSectionOfRDMRecords as SitemapSectionOfRDMRecords
from .theme.views import notification_settings as notification_settings
from .users.schemas import (
    NotificationsUserSchema as NotificationsUserSchema,
    UserPreferencesNotificationsSchema as UserPreferencesNotificationsSchema,
)

RECORDS_REST_ENDPOINTS: dict[str, dict[str, Any]]
RECORDS_UI_ENDPOINTS: dict[str, dict[str, str]]

def _(x: str) -> str: ...

TRUSTED_HOSTS: list[str]
MAX_CONTENT_LENGTH: int
SECRET_KEY: str
SESSION_COOKIE_SECURE: bool
SESSION_COOKIE_SAMESITE: str
RATELIMIT_STORAGE_URI: str
RATELIMIT_AUTHENTICATED_USER: str
RATELIMIT_GUEST_USER: str
BABEL_DEFAULT_LOCALE: str
BABEL_DEFAULT_TIMEZONE: str
APP_THEME: list[str]
BASE_TEMPLATE: str
COVER_TEMPLATE: str
SETTINGS_TEMPLATE: str
THEME_FOOTER_TEMPLATE: str
THEME_FRONTPAGE: bool
THEME_FRONTPAGE_TITLE: str
THEME_HEADER_TEMPLATE: str
THEME_FRONTPAGE_TEMPLATE: str
THEME_HEADER_LOGIN_TEMPLATE: str
THEME_ERROR_TEMPLATE: str

def _get_package_version() -> str: ...

THEME_GENERATOR: str
THEME_LOGO: str
THEME_SITENAME: str
THEME_TWITTERHANDLE: str
THEME_SHOW_FRONTPAGE_INTRO_SECTION: bool
THEME_JAVASCRIPT_TEMPLATE: str

def files_rest_permission_factory(obj: Model, action: str) -> Denial: ...

FILES_REST_PERMISSION_FACTORY = files_rest_permission_factory

FILES_REST_CHECKSUM_VERIFICATION_URI_PREFIXES: list[str]
FILES_REST_STORAGE_CLASS_LIST: dict[str, str]
FILES_REST_DEFAULT_STORAGE_CLASS: str
FORMATTER_BADGES_ALLOWED_TITLES: list[str]
FORMATTER_BADGES_TITLE_MAPPING: dict[str, str]
MAIL_SUPPRESS_SEND: bool
MAIL_DEFAULT_SENDER: str
COLLECT_STORAGE: str
ACCOUNTS_SESSION_REDIS_URL: str
ACCOUNTS_USERINFO_HEADERS: bool
ACCOUNTS_USER_PREFERENCES_SCHEMA: UserPreferencesNotificationsSchema
SECURITY_EMAIL_SUBJECT_REGISTER: str
USERPROFILES_EXTEND_SECURITY_FORMS: bool
BROKER_URL: str
CELERY_BEAT_SCHEDULE: dict[str, dict[str, Any]]
CELERY_BROKER_URL: str
CELERY_RESULT_BACKEND: str
SQLALCHEMY_DATABASE_URI: str
SQLALCHEMY_ECHO: bool
SQLALCHEMY_ENGINE_OPTIONS: dict[str, Any]
DB_VERSIONING_USER_MODEL: str | None
JSONSCHEMAS_REGISTER_ENDPOINTS_API: bool
JSONSCHEMAS_REGISTER_ENDPOINTS_UI: bool
JSONSCHEMAS_HOST: str
RECORDS_REFRESOLVER_CLS: str
RECORDS_REFRESOLVER_STORE: str
OAISERVER_ID_PREFIX: str
OAISERVER_SEARCH_CLS: str
OAISERVER_ID_FETCHER: str
OAISERVER_METADATA_FORMATS: dict[str, dict[str, str]]
OAISERVER_LAST_UPDATE_KEY: str
OAISERVER_CREATED_KEY: str
OAISERVER_RECORD_CLS: str
OAISERVER_RECORD_SETS_FETCHER: str
OAISERVER_RECORD_INDEX: LocalProxy
OAISERVER_GETRECORD_FETCHER: str
DEBUG_TB_INTERCEPT_REDIRECTS: bool
CACHE_REDIS_URL: str
CACHE_TYPE: str
ACCESS_CACHE: str
SEARCH_HOSTS: list[dict[str, int | str]]
REST_CSRF_ENABLED: bool
SEARCH_UI_SEARCH_TEMPLATE: str
APP_RDM_DEPOSIT_FORM_TEMPLATE: str
APP_RDM_USER_DASHBOARD_ROUTES: dict[str, str]
APP_RDM_ROUTES: dict[str, str]
APP_RDM_RECORD_EXPORTERS: dict[str, dict[str, Any]]
APP_RDM_RECORD_LANDING_PAGE_EXTERNAL_LINKS: list[
    dict[str, str | Callable[[RecordItem | None], Iterable[dict[str, Incomplete]] | None]]
]
APP_RDM_DEPOSIT_NG_FILES_UI_ENABLED: bool
APP_RDM_DEPOSIT_FORM_COLLAPSE_EMPTY_SECTIONS: bool
APP_RDM_DEPOSIT_FORM_DEFAULTS: dict[str, Any]
APP_RDM_DEPOSIT_FORM_CUSTOM_FIELD_DEFAULTS: dict[str, Any]
APP_RDM_DEPOSIT_FORM_AUTOCOMPLETE_NAMES: str
APP_RDM_DEPOSIT_FORM_QUOTA: dict[str, int]
APP_RDM_DISPLAY_DECIMAL_FILE_SIZES: bool
APP_RDM_DEPOSIT_FORM_PUBLISH_MODAL_EXTRA: str
APP_RDM_RECORD_LANDING_PAGE_TEMPLATE: str
APP_RDM_RECORD_LANDING_PAGE_FAIR_SIGNPOSTING_LEVEL_1_ENABLED: bool
APP_RDM_RECORD_THUMBNAIL_SIZES: list[int]
APP_RDM_DETAIL_SIDE_BAR_TEMPLATES: list[str]
APP_RDM_FILES_INTEGRITY_REPORT_TEMPLATE: str
APP_RDM_FILES_INTEGRITY_REPORT_SUBJECT: str
APP_RDM_ADMIN_EMAIL_RECIPIENT: str
APP_RDM_IDENTIFIER_SCHEMES_UI: dict[str, dict[str, str]]
COMMUNITIES_SERVICE_COMPONENTS: list[type[ServiceComponent]]

COMMUNITIES_SUB_REQUEST_CLS = RDMSubCommunityRequest
COMMUNITIES_SUB_INVITATION_REQUEST_CLS = RDMSubCommunityInvitationRequest

COMMUNITIES_ERROR_HANDLERS: dict[type[Exception], Callable[[Exception], Response]]
COMMUNITIES_RECORDS_SEARCH: dict[str, list[str]]
RDM_REQUESTS_ROUTES: dict[str, str]
RDM_COMMUNITIES_ROUTES: dict[str, str]
RDM_SEARCH_USER_COMMUNITIES: dict[str, list[str]]
RDM_SEARCH_USER_REQUESTS: dict[str, list[str]]
RDM_CITATION_STYLES: list[tuple[str, str]]
RDM_CITATION_STYLES_DEFAULT: str
IIIF_PREVIEW_TEMPLATE: str
IIIF_API_DECORATOR_HANDLER: Incomplete | None
IIIF_SIMPLE_PREVIEWER_NATIVE_EXTENSIONS: list[str]
IIIF_SIMPLE_PREVIEWER_SIZE: str
IIIF_FORMATS: dict[str, str]
IIIF_FORMATS_PIL_MAP: dict[str, str]
PREVIEWABLE_ZIP_PREVIEWER_NATIVE_EXTENSIONS: list[str]
PREVIEWER_PREFERENCE: list[str]
PREVIEWER_ABSTRACT_TEMPLATE: str
PREVIEWER_CONTAINER_ITEM_PREFERENCE: list[str]
RECORDS_RESOURCES_IMAGE_FORMATS: list[str]
PAGES_DEFAULT_TEMPLATE: str
PAGES_TEMPLATES: list[tuple[str, str]]
APP_RDM_PAGES: dict[str, str]
STATS_EVENTS: dict[str, dict[str, Any]]
STATS_AGGREGATIONS: dict[str, dict[str, Any]]
STATS_QUERIES: dict[str, dict[str, Any]]

STATS_PERMISSION_FACTORY = permissions_policy_lookup_factory

NOTIFICATIONS_BACKENDS: dict[str, EmailNotificationBackend]
NOTIFICATIONS_BUILDERS: dict[str, type[NotificationBuilder]]
NOTIFICATIONS_ENTITY_RESOLVERS: list[EmailResolver | ServiceResultResolver]

NOTIFICATIONS_SETTINGS_VIEW_FUNCTION = notification_settings
USERS_RESOURCES_SERVICE_SCHEMA = NotificationsUserSchema
REQUESTS_PERMISSION_POLICY = RDMRequestsPermissionPolicy

REQUESTS_ERROR_HANDLERS: dict[
    type[InvalidAccessRestrictions | CannotExecuteActionError | NoSuchActionError | RequestLockedError],
    Callable[[Exception], Response],
]
USER_DASHBOARD_MENU_OVERRIDES: dict[str, dict[str, Any]]
ADMINISTRATION_DISPLAY_VERSIONS: list[tuple[str, str]]
ADMINISTRATION_THEME_BASE_TEMPLATE: str
APP_RDM_SUBCOMMUNITIES_LABEL: str
RDM_DETAIL_SIDE_BAR_MANAGE_ATTRIBUTES_EXTENSION_TEMPLATE: str | None
SITEMAP_SECTIONS: list[SitemapSectionOfCommunities | SitemapSectionOfRDMRecords]
APP_RDM_MODERATION_REQUEST_SEARCH: dict[str, list[str]]
APP_RDM_MODERATION_REQUEST_SORT_OPTIONS: dict[str, dict[str, Any]]
APP_RDM_MODERATION_REQUEST_FACETS: dict[str, dict[str, Any]]
VCS_TEMPLATE_INDEX: str
VCS_TEMPLATE_INDEX_ITEM: str
VCS_TEMPLATE_VIEW: str
VCS_TEMPLATE_REPO_SWITCH: str
VCS_TEMPLATE_RELEASE_ITEM: str
MULTIPROFILER_BASE_TEMPLATE: str
MULTIPROFILER_IGNORED_ENDPOINTS: list[str]
MULTIPROFILER_PERMISSION: Callable[[], bool]
