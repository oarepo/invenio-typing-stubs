# Written by rpte-stubs. Put changes into stubs.toml, not here. ba74a363e92d2c32
import functools
from collections import defaultdict
from dataclasses import dataclass, field
from typing import Any

from flask_babel.speaklater import LazyString
from invenio_checks.base import Check as Check
from invenio_checks.models import CheckConfig as CheckConfig, CheckRun
from invenio_checks.utils import classproperty as classproperty, translate_field as translate_field
from invenio_drafts_resources.records.api import Draft, Record
from invenio_i18n import lazy_gettext as _l

type _JSON = dict[str, Any]

@dataclass
class FileFormatSpec:
    id: str
    name: str
    extensions: list[str]
    classifiers: list[str] = field(default_factory=list)
    alternatives: list[str] = field(default_factory=list)

class FileFormatDatabase(dict):
    _ext_lookup: defaultdict

    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
    def get_by_extension(self, ext: str) -> set[str]: ...
    @classmethod
    def load(cls, data: dict[str, dict]) -> FileFormatDatabase: ...

@dataclass
class CheckResult:
    id: str
    title: str | LazyString
    description: str | LazyString
    errors: list[dict] = field(default_factory=list)
    success: bool = ...

    def to_dict(self) -> _JSON: ...

class FileFormatsCheck(Check):
    id: str
    title: str | LazyString
    description: str | LazyString
    sort_order: int
    sync: bool
    target_type: str
    _known_formats_cfg: str
    default_messages: dict[str, LazyString]

    @classproperty
    @functools.cache
    def known_formats(cls) -> FileFormatDatabase: ...
    def run(
        self, record: Draft | Record, config: CheckConfig, previous_run: CheckRun | None = None, **kwargs: Any
    ) -> tuple[CheckResult, dict[str, Any]]: ...
