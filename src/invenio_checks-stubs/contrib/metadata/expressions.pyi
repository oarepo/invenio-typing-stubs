# Written by rpte-stubs. Put changes into stubs.toml, not here. d87255acc875602c
from dataclasses import dataclass, field
from typing import Any, Optional

from flask_babel.speaklater import LazyString
from invenio_drafts_resources.records.api import Draft, Record
from invenio_i18n import gettext as _, lazy_gettext as _l
from invenio_records.systemfields.relations.results import RelationResult as RelationResult

@dataclass
class ExpressionResult:
    success: bool
    path: Optional[str] = field(default=None)
    value: Optional[str] = field(default=None)
    message: Optional[str] = field(default=None)

class Expression:
    def evaluate(self, record: Any) -> ExpressionResult: ...

class FieldExpression(Expression):
    FIELD_MISSING: LazyString
    field_path: str

    def __init__(self, field_path: str) -> None: ...
    def evaluate(self, record: dict[str, dict[str, str]] | Draft | Record) -> ExpressionResult: ...
    def _get_nested_field(
        self, obj: dict[str, dict[str, str]] | Draft | Record, path: str
    ) -> list[dict[str, dict[str, str]]] | str: ...

class ComparisonExpression(Expression):
    NOT_EQUAL: LazyString
    EQUAL: LazyString
    NOT_CONTAINS: LazyString
    CONTAINS: LazyString
    NOT_IN: LazyString
    IN: LazyString
    BELOW_MIN: LazyString
    ABOVE_MAX: LazyString
    VALID_OPERATORS: list[str]
    left: FieldExpression
    operator: str
    right: int | list[str] | str

    def __init__(self, left: FieldExpression, operator: str, right: int | list[str] | str) -> None: ...
    def evaluate(self, record: dict[str, dict[str, str]] | Draft | Record) -> ExpressionResult: ...
    def _get_comparable_value(self, value: list[dict[str, dict[str, str]]] | str) -> tuple[int, str]: ...
    def _check_min(self, left_value: list[dict[str, dict[str, str]]] | str, path: str) -> tuple[bool, str | None]: ...
    def _check_max(self, left_value: list[dict[str, dict[str, str]]] | str, path: str) -> tuple[bool, str]: ...

class LogicalExpression(Expression):
    VALID_OPERATORS: list[str]
    operator: str
    expressions: list[FieldExpression]

    def __init__(self, operator: str, expressions: list[FieldExpression]) -> None: ...
    def evaluate(self, record: Draft | Record) -> ExpressionResult: ...

class ListExpression(Expression):
    LIST_MISSING: LazyString
    NOT_A_LIST: LazyString
    NO_ITEMS: LazyString
    NO_ITEMS_MATCH: LazyString
    NOT_ALL_ITEMS_MATCH: LazyString
    VALID_OPERATORS: list[str]
    operator: str
    path: str
    predicate: ComparisonExpression | FieldExpression

    def __init__(self, operator: str, path: str, predicate: Expression | None = None) -> None: ...
    def evaluate(self, record: Draft | Record) -> ExpressionResult: ...
    def _get_nested_field(self, obj: Draft | Record, path: str) -> list[dict[str, Any]]: ...
