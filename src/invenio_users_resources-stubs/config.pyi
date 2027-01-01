# Written by rpte-stubs. Put changes into stubs.toml, not here. c2c838158762aafa
from typing import Any

from invenio_users_resources.services.schemas import UserSchema
from marshmallow import Schema
from marshmallow.fields import String

USERS_RESOURCES_AVATAR_COLORS: list[str]

USERS_RESOURCES_SERVICE_SCHEMA = UserSchema

USERS_RESOURCES_SEARCH: dict[str, list[str]]
USERS_RESOURCES_SORT_OPTIONS: dict[str, dict[str, Any]]
USERS_RESOURCES_SEARCH_FACETS: dict[str, dict[str, Any]]
USERS_RESOURCES_MODERATION_LOCK_DEFAULT_TIMEOUT: int
USERS_RESOURCES_MODERATION_LOCK_RENEWAL_TIMEOUT: int
USERS_RESOURCES_DOMAINS_SEARCH: dict[str, list[str]]
USERS_RESOURCES_DOMAINS_SORT_OPTIONS: dict[str, dict[str, Any]]
USERS_RESOURCES_DOMAINS_SEARCH_FACETS: dict[str, dict[str, Any]]
USERS_RESOURCES_GROUPS_ADMIN_SORT_OPTIONS: dict[str, dict[str, Any]]
USERS_RESOURCES_GROUPS_ADMIN_SEARCH: dict[str, list[str]]
USERS_RESOURCES_GROUPS_ADMIN_FACETS: dict[str, dict[str, Any]]
USERS_RESOURCES_PROTECTED_GROUP_NAMES: list[str]

class OrgPropsSchema(Schema):
    country: String

USERS_RESOURCES_DOMAINS_ORG_SCHEMA = OrgPropsSchema

USERS_RESOURCES_GROUPS_ENABLED: bool
