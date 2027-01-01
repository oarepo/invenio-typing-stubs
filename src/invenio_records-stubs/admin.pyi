# Written by rpte-stubs. Put changes into stubs.toml, not here. 009198902179a60c
from typing import Any

from _typeshed import Incomplete
from flask_admin.contrib.sqla import ModelView
from flask_babel.speaklater import LazyString

from .models import RecordMetadata

type _JSON = dict[str, Any]

class RecordMetadataModelView(ModelView):
    filter_converter: Incomplete
    can_create: bool
    can_edit: bool
    can_delete: bool
    can_view_details: bool
    column_list: tuple[str, str, str, str]
    column_details_list: tuple[str, str, str, str, str]
    column_labels: _JSON
    column_formatters: _JSON
    column_filters: tuple[str, str]
    column_default_sort: tuple[str, bool]
    page_size: int

    def delete_model(self, model: RecordMetadata) -> bool: ...

record_adminview: dict[str, LazyString | type[RecordMetadataModelView | RecordMetadata]]
