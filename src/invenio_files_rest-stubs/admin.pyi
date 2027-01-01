# Written by rpte-stubs. Put changes into stubs.toml, not here. 1078d203bc6277da
from collections.abc import Callable
from typing import Any

from _typeshed import Incomplete
from flask_admin.actions import action
from flask_admin.contrib.sqla import ModelView
from flask_wtf.form import FlaskForm as _FlaskForm
from invenio_db import db as db
from markupsafe import Markup
from wtforms.fields.core import Field

from .models import (
    Bucket as Bucket,
    FileInstance as FileInstance,
    Location as Location,
    MultipartObject as MultipartObject,
    ObjectVersion as ObjectVersion,
    slug_pattern as slug_pattern,
)
from .tasks import verify_checksum as verify_checksum

type _JSON = dict[str, Any]

def _(x: str) -> str: ...
def require_slug(form: _FlaskForm | None, field: Field) -> None: ...
def link(
    text: str,
    link_func: Callable[[Location], str]
    | Callable[[Bucket], str]
    | Callable[[ObjectVersion], str]
    | Callable[[FileInstance], str]
    | Callable[[MultipartObject], str],
) -> Callable[
    [
        LocationModelView | BucketModelView | ObjectModelView | FileInstanceModelView | MultipartObjectModelView,
        Incomplete,
        Location | Bucket | ObjectVersion | FileInstance | MultipartObject,
        str,
    ],
    Markup,
]: ...

class LocationModelView(ModelView):
    filter_converter: Incomplete
    can_create: bool
    can_edit: bool
    can_delete: bool
    can_view_details: bool
    column_formatters: _JSON
    column_details_list: tuple[str, str, str, str, str, str]
    column_list: tuple[str, str, str, str, str, str]
    column_labels: _JSON
    column_filters: tuple[str, str, str]
    column_searchable_list: tuple[str, str]
    column_default_sort: str
    form_base_class: type[_FlaskForm]
    form_columns: tuple[str, str, str]
    form_args: dict[str, dict[str, list[Callable[[_FlaskForm | None, Field], None]]]]
    page_size: int

class BucketModelView(ModelView):
    filter_converter: Incomplete
    can_create: bool
    can_delete: bool
    can_edit: bool
    can_view_details: bool
    column_formatters: _JSON
    column_details_list: tuple[str, ...]
    column_list: tuple[str, ...]
    column_labels: _JSON
    column_filters: tuple[str, str, str, str, str, str, str]
    column_default_sort: tuple[str, bool]
    form_base_class: type[_FlaskForm]
    form_columns: tuple[str, str, str, str, str]
    form_choices: dict[str, Incomplete]
    page_size: int

class ObjectModelView(ModelView):
    filter_converter: Incomplete
    can_create: bool
    can_edit: bool
    can_delete: bool
    can_view_details: bool
    column_formatters: _JSON
    column_labels: _JSON
    column_list: tuple[str, ...]
    column_searchable_list: tuple[str]
    column_details_list: tuple[str, ...]
    column_filters: tuple[str, ...]
    column_sortable_list: tuple[str, str, str, str, str, str]
    column_default_sort: tuple[str, bool]
    page_size: int

class FileInstanceModelView(ModelView):
    filter_converter: Incomplete
    can_create: bool
    can_edit: bool
    can_delete: bool
    can_view_details: bool
    column_formatters: _JSON
    column_labels: _JSON
    column_list: tuple[str, ...]
    column_searchable_list: tuple[str, str, str]
    column_details_list: tuple[str, ...]
    column_filters: tuple[str, ...]
    column_default_sort: tuple[str, bool]
    page_size: int

    @action("verify_checksum", _("Run fixity check"))
    def action_verify_checksum(self, ids: list[str]) -> None: ...

class MultipartObjectModelView(ModelView):
    filter_converter: Incomplete
    can_create: bool
    can_edit: bool
    can_delete: bool
    can_view_details: bool
    column_formatters: _JSON
    column_labels: _JSON
    column_list: tuple[str, str, str, str, str]
    column_details_list: tuple[str, str, str, str, str]
    column_filters: tuple[str, str, str, str]
    column_default_sort: tuple[str, bool]
    page_size: int

location_adminview: dict[str, str | type[LocationModelView | Location]]
bucket_adminview: dict[str, str | type[BucketModelView | Bucket]]
object_adminview: dict[str, str | type[ObjectModelView | ObjectVersion]]
fileinstance_adminview: dict[str, str | type[FileInstanceModelView | FileInstance]]
multipartobject_adminview: dict[str, str | type[MultipartObjectModelView | MultipartObject]]
