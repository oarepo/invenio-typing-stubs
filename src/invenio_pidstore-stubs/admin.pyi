# Written by rpte-stubs. Put changes into stubs.toml, not here. affb91a527be020c
from typing import Any

from _typeshed import Incomplete
from flask_admin.contrib.sqla import ModelView
from flask_admin.contrib.sqla.filters import FilterEqual
from flask_sqlalchemy.query import Query
from jinja2.runtime import Context
from markupsafe import Markup
from sqlalchemy.orm.util import AliasedClass

from .models import PersistentIdentifier as PersistentIdentifier, PIDStatus as PIDStatus

type _JSON = dict[str, Any]

def _(x: str) -> str: ...
def object_formatter(
    v: PersistentIdentifierModelView | None, c: Context | None, m: PersistentIdentifier, p: str | None
) -> Markup | str: ...

class FilterUUID(FilterEqual):
    def apply(self, query: Query, value: str, alias: AliasedClass | None) -> Query: ...

class PersistentIdentifierModelView(ModelView):
    can_create: bool
    can_edit: bool
    can_delete: bool
    can_view_details: bool
    column_display_all_relations: bool
    column_list: tuple[str, str, str, str, str, str, str, str]
    column_labels: _JSON
    column_filters: tuple[str, str, str, FilterUUID, Incomplete]
    column_searchable_list: tuple[str]
    column_default_sort: tuple[str, bool]
    column_formatters: _JSON
    page_size: int

pid_adminview: dict[str, str | type[PersistentIdentifierModelView | PersistentIdentifier]]
