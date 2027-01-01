# Written by rpte-stubs. Put changes into stubs.toml, not here. 9a827d8d105d473b
from collections.abc import Mapping
from functools import partial
from typing import Any

from flask_babel.speaklater import LazyString
from invenio_administration.views.base import AdminResourceListView
from invenio_rdm_records.services.schemas.record import RDMRecordSchema
from invenio_rdm_records.services.schemas.tombstone import TombstoneSchema

class RecordAdminListView(AdminResourceListView):
    api_endpoint: str
    name: str
    resource_config: str
    search_request_headers: Mapping[str, str]
    title: LazyString
    menu_label: LazyString
    category: LazyString
    icon: str
    template: str
    extension_name: str
    order: int
    display_search: bool
    display_delete: bool
    display_edit: bool
    display_create: bool
    item_field_list: Mapping[str, Mapping[str, LazyString | int | str]]
    actions: dict[str, Mapping[str, Any]]
    search_config_name: str
    search_facets_config_name: str
    search_sort_config_name: str

    def _get_delete_schema(self) -> type[TombstoneSchema]: ...
    @classmethod
    def get_service_schema(cls) -> RDMRecordSchema: ...
    def get_actions(self) -> dict[str, dict[str, LazyString | int | type[TombstoneSchema] | None]]: ...
    def init_search_config(self) -> partial[dict[str, Any]]: ...

class DraftAdminListView(AdminResourceListView):
    api_endpoint: str
    name: str
    resource_config: str
    search_request_headers: Mapping[str, str]
    title: LazyString
    menu_label: LazyString
    category: LazyString
    icon: str
    template: str
    extension_name: str
    order: int
    display_search: bool
    display_delete: bool
    display_edit: bool
    display_create: bool
    item_field_list: Mapping[str, Mapping[str, LazyString | int | str]]
    actions: dict[str, Mapping[str, Any]]
    search_config_name: str
    search_facets_config_name: str
    search_sort_config_name: str

    def init_search_config(self) -> partial[dict[str, Any]]: ...
