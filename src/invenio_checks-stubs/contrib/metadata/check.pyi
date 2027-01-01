# Written by rpte-stubs. Put changes into stubs.toml, not here. ccc3514fde6b650d
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any, ClassVar, Dict, List, Self

from flask_babel.speaklater import LazyString
from invenio_checks.base import Check as Check, CheckResult as CheckResult
from invenio_checks.contrib.metadata.rules import Rule
from invenio_checks.models import CheckConfig as CheckConfig, CheckRun
from invenio_checks.utils import translate_field as translate_field
from invenio_drafts_resources.records.api import Draft, Record
from invenio_i18n import gettext as _, lazy_gettext as _l

from .rules import RuleParser as RuleParser, RuleResult as RuleResult

type _JSON = dict[str, Any]

@dataclass
class MetadataCheckResult(CheckResult):
    rule_results: List[RuleResult] = field(default_factory=list)
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    success: ClassVar[bool]

    def add_rule_result(self, rule_result: RuleResult) -> None: ...
    def to_dict(self) -> _JSON: ...

class MetadataCheck(Check):
    id: str
    title: str | LazyString
    description: str | LazyString
    sort_order: int
    sync: bool

    def validate_config(self, config: dict[str, list[dict[str, Any]]]) -> bool: ...
    def run(
        self, record: Draft | Record, config: CheckConfig, previous_run: CheckRun | None = None, **kwargs: Any
    ) -> tuple[MetadataCheckResult, dict[str, Any]]: ...
    def to_service_errors(self, rule_result: RuleResult) -> List[Dict]: ...

class MetadataCheckConfig:
    id: str
    title: str | LazyString
    description: str | LazyString
    rules: list[Rule]

    def __init__(self, id: str, title: str, description: str, rules: list[Rule] | None = None) -> None: ...
    @classmethod
    def from_dict(cls, config: dict[str, Any]) -> Self: ...
    def evaluate(self, record: Draft | Record) -> MetadataCheckResult: ...
