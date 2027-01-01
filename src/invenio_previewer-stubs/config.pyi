# Written by rpte-stubs. Put changes into stubs.toml, not here. 1b5397fdad1a2f34
from collections.abc import Callable
from typing import Any

from invenio_pidstore.models import PersistentIdentifier
from invenio_records.api import Record

PREVIEWER_CSV_VALIDATION_BYTES: int
PREVIEWER_CSV_SNIFFER_ALLOWED_DELIMITERS: str | None
PREVIEWER_CHARDET_BYTES: int
PREVIEWER_CHARDET_CONFIDENCE: float
PREVIEWER_MAX_FILE_SIZE_BYTES: int
PREVIEWER_MAX_IMAGE_SIZE_BYTES: float
PREVIEWER_TXT_MAX_BYTES: int
PREVIEWER_CSV_MAX_BYTES: int
PREVIEWER_ZIP_MAX_FILES: int
PREVIEWER_ZIP_MAX_BYTES: int
PREVIEWER_PDF_JS_ENABLE_SCRIPTING: bool
PREVIEWER_PDF_JS_DOCUMENT_INIT_PARAMS: dict[str, Any] | None
PREVIEWER_PREFERENCE: list[str]
PREVIEWER_ABSTRACT_TEMPLATE: str
PREVIEWER_BASE_CSS_BUNDLES: list[str]
PREVIEWER_BASE_JS_BUNDLES: list[str]
PREVIEWER_RECORD_FILE_FACOTRY: Callable[[PersistentIdentifier, Record, str | None], Any] | str | None
PREVIEWER_WEB_ARCHIVE_RANGE_REQUESTS: bool
