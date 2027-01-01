# Written by rpte-stubs. Put changes into stubs.toml, not here. d4018277f0c316d2
from collections.abc import Callable
from typing import Any

from invenio_app.limiter import set_rate_limit as set_rate_limit

RATELIMIT_APPLICATION = set_rate_limit

RATELIMIT_STRATEGY: str
RATELIMIT_HEADERS_ENABLED: bool
RATELIMIT_STORAGE_URI: str
RATELIMIT_KEY_FUNC: Callable[[], str] | str | None
RATELIMIT_PER_ENDPOINT: dict[str, str]
RATELIMIT_AUTHENTICATED_USER: str
RATELIMIT_GUEST_USER: str
APP_THEME: list[str] | str | None
APP_ENABLE_SECURE_HEADERS: bool
APP_DEFAULT_SECURE_HEADERS: dict[str, Any]
TRUSTED_HOSTS: list[str] | None
APP_HEALTH_BLUEPRINT_ENABLED: bool
APP_REQUESTID_HEADER: str
