# Written by rpte-stubs. Put changes into stubs.toml, not here. 938acfe4b54236aa
from functools import _lru_cache_wrapper

from flask_babel.speaklater import LazyString as _LazyString
from invenio_checks.base import Check
from invenio_checks.contrib.file_formats import FileFormatDatabase, FileFormatsCheck
from invenio_checks.models import CheckRun
from invenio_i18n import LazyString as LazyString
from invenio_i18n.ext import current_i18n as current_i18n
from marshmallow_utils.fields.babel import gettext_from_dict as gettext_from_dict

def _get_locale_settings() -> tuple[str, str]: ...
def translate_field(field_value: dict[str, str] | _LazyString | str) -> str: ...
def aggregate_checks_severity(checks: list[CheckRun], check_class_id: str) -> str: ...
def get_visible_checks(
    checks: list[CheckRun], receiver_community_id: str
) -> tuple[list[CheckRun], set[type[Check]]]: ...

class classproperty:
    def __init__(self, func: _lru_cache_wrapper) -> None: ...
    def __get__(self, _: FileFormatsCheck, owner: type[FileFormatsCheck]) -> FileFormatDatabase: ...
