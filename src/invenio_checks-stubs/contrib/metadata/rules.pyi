# Written by rpte-stubs. Put changes into stubs.toml, not here. 8d0ff3c2c1203954
from dataclasses import dataclass
from typing import Any, List, Optional, Self, Union

from flask_babel.speaklater import LazyString
from invenio_checks.contrib.metadata.expressions import Expression
from invenio_drafts_resources.records.api import Draft, Record

from .expressions import (
    ComparisonExpression as ComparisonExpression,
    ExpressionResult as ExpressionResult,
    FieldExpression as FieldExpression,
    ListExpression as ListExpression,
    LogicalExpression as LogicalExpression,
)

type _JSON = dict[str, Any]

class Rule:
    id: str
    title: str | LazyString
    message: dict[str, str] | str
    description: str | LazyString
    level: str
    condition: ComparisonExpression | None
    checks: list[ComparisonExpression | FieldExpression | ListExpression | LogicalExpression]
    error_path: str | None

    def __init__(
        self,
        id: str,
        title: dict[str, str] | str,
        message: dict[str, str] | str,
        level: str,
        description: str | None = None,
        condition: ComparisonExpression | None = None,
        checks: list[Expression] | None = None,
        error_path: str | None = None,
    ) -> None: ...
    def evaluate(self, record: Draft | Record) -> RuleResult: ...

@dataclass
class RuleResult:
    rule_id: str
    rule_title: Union[str, dict[str, str]]
    rule_message: Union[str, dict[str, str]]
    rule_description: Union[str, dict[str, str]]
    level: str
    success: bool
    check_results: List[ExpressionResult]
    error_path: Optional[str] = ...
    skipped: bool = ...

    @classmethod
    def from_rule(
        cls, rule: Rule, success: bool, check_results: List[ExpressionResult], skipped: bool = False
    ) -> Self: ...
    def to_dict(self) -> _JSON: ...

class ExpressionParser:
    @classmethod
    def parse(
        cls, config: dict[str, Any]
    ) -> ComparisonExpression | FieldExpression | ListExpression | LogicalExpression: ...

class RuleParser:
    @classmethod
    def parse(cls, config: dict[str, Any]) -> Rule: ...
