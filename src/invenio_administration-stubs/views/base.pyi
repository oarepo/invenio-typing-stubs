# Written by rpte-stubs. Put changes into stubs.toml, not here. ba2bab52b0d1a33e
from collections.abc import Mapping, Sequence
from functools import partial
from typing import Any

from _typeshed import Incomplete
from flask.views import MethodView
from flask_babel.speaklater import LazyString
from flask_principal import IdentityContext
from flask_resources.resources import Resource
from invenio_access.permissions import Permission
from invenio_administration.admin import Administration
from invenio_administration.errors import (
    InvalidActionsConfiguration as InvalidActionsConfiguration,
    InvalidExtensionName as InvalidExtensionName,
    InvalidResource as InvalidResource,
    MissingDefaultGetView as MissingDefaultGetView,
    MissingExtensionName as MissingExtensionName,
    MissingResourceConfiguration as MissingResourceConfiguration,
)
from invenio_administration.marshmallow_utils import jsonify_schema as jsonify_schema
from invenio_administration.permissions import administration_permission as administration_permission
from invenio_base import invenio_url_for as invenio_url_for
from invenio_i18n import lazy_gettext as _
from invenio_records_resources.resources.errors import ErrorHandlersMixin
from invenio_records_resources.services.records.facets.facets import Facet
from invenio_search_ui.searchconfig import search_app_config as search_app_config
from marshmallow.schema import Schema

class AdminView(MethodView):
    extension_name: str | None
    name: str | None
    category: LazyString | str | None
    template: str
    url: str | None
    menu_label: LazyString | str | None
    order: int | None
    icon: str | None
    decorators: Sequence[IdentityContext]
    administration: Administration

    def get_permission(self) -> Permission: ...
    def __init__(
        self,
        name: str = ...,
        category: LazyString | str | None = None,
        url: str | None = None,
        extension_name: str | None = None,
        admin: Administration | None = None,
        order: int = 0,
        icon: str | None = None,
    ) -> None: ...
    @staticmethod
    def disabled() -> bool: ...
    @property
    def endpoint(self) -> str: ...
    @classmethod
    def _get_view_extension(cls, extension_name: str | None = None) -> Incomplete: ...
    def _get_view_url(self, url: str | None) -> str: ...
    def _get_template(self) -> str: ...
    def render(self, **kwargs: Any) -> str: ...
    def get(self) -> str: ...

class AdminResourceBaseView(AdminView):
    display_edit: bool
    display_delete: bool
    resource_config: str | None
    resource: Any
    actions: dict[str, Mapping[str, Any]]
    schema: Schema | None
    api_endpoint: str | None
    api_endpoint_name: str | None
    pid_path: str
    title: LazyString | str | None
    resource_name: str | None
    create_view_name: str | None
    list_view_name: LazyString | str | None
    request_headers: Mapping[str, str]

    def __init__(
        self,
        name: str = ...,
        category: LazyString | str | None = None,
        url: str | None = None,
        extension_name: str | None = None,
        admin: Administration | None = None,
        order: int = 0,
        icon: str | None = None,
    ) -> None: ...
    @classmethod
    def set_schema(cls) -> None: ...
    @classmethod
    def set_resource(cls, extension_name: str | None = None) -> None: ...
    @classmethod
    def _get_resource(cls, extension_name: str | None = None) -> Resource | ErrorHandlersMixin: ...
    @classmethod
    def get_service_schema(cls) -> Schema: ...
    def _schema_to_json(self, schema: Schema) -> dict[str, dict[str, Any]]: ...
    def get_api_endpoint(self, **kwargs: Any) -> str: ...
    def get_actions(self) -> dict[str, dict[str, Any]]: ...
    def serialize_actions(self) -> dict[str, dict[str, Any]]: ...
    def get_list_view_endpoint(self) -> str: ...
    def get_create_view_endpoint(self) -> str | None: ...

class AdminResourceDetailView(AdminResourceBaseView):
    display_edit: bool
    display_delete: bool
    name: str | None
    item_field_exclude_list: list[str] | None
    item_field_list: Mapping[str, Mapping[str, bool | LazyString | int]] | None
    template: str
    title: LazyString

    def get_context(
        self, pid_value: str | None = None
    ) -> dict[
        str,
        bool
        | str
        | None
        | list[str]
        | LazyString
        | dict[str, dict[str, Any]]
        | Mapping[str, str]
        | Mapping[str, Mapping[str, bool | LazyString | int]],
    ]: ...
    def get(self, pid_value: str | None = None) -> str: ...

class AdminFormView(AdminResourceBaseView):
    form_fields: Mapping[str, Mapping[str, Any]] | None
    display_read_only: bool

    def get(self, pid_value: str | None = None) -> str: ...

class AdminResourceEditView(AdminFormView):
    template: str
    title: LazyString | str

class AdminResourceCreateView(AdminFormView):
    template: str
    title: LazyString | str

class AdminResourceListView(AdminResourceBaseView):
    template: str
    display_read: bool
    display_create: bool
    display_search: bool
    search_config_name: str | None
    search_facets_config_name: str | None
    search_sort_config_name: str | None
    sort_options: dict[str, Mapping[str, Any]]
    available_facets: dict[str, Facet]
    item_field_exclude_list: list[str] | None
    item_field_list: Mapping[str, Mapping[str, LazyString | int | str]] | None
    item_api_endpoint: str | None
    title: LazyString | str | None
    search_request_headers: Mapping[str, str]

    def get_search_request_headers(self, **kwargs: Any) -> dict[str, str]: ...
    def get_search_app_name(self, **kwargs: Any) -> str: ...
    def init_search_config(self, **kwargs: Any) -> partial[dict[str, Any]]: ...
    def get_sort_options(self) -> Mapping[str, Mapping[str, Any]]: ...
    def get_available_facets(self) -> Mapping[str, Facet]: ...
    def get_context(self, **kwargs: Any) -> dict[str, Any]: ...
    def get(self, **kwargs: Any) -> str: ...

class AdminResourceViewSet:
    extension_name: str | None
    name: str | None
    category: LazyString | str | None
    template: str
    url: str | None
    menu_label: LazyString | str | None
    resource_config: str | None
    resource: Resource | ErrorHandlersMixin | None
    schema: Schema | None
    api_endpoint: str | None
    api_endpoint_name: str | None
    pid_path: str
    title: LazyString | str | None
    actions: dict[str, Mapping[str, Any]] | None
    create_view_name: str | None
    edit_view_name: str | None
    details_view_name: str | None
    list_view_name: LazyString | str | None
    display_create: bool
    display_read: bool
    display_edit: bool
    display_delete: bool
    sort_options: tuple[Incomplete, ...]
    available_filters: Incomplete | None
    item_field_exclude_list: list[str] | None
    item_field_list: Mapping[str, Mapping[str, bool | LazyString | int | str]] | None

    def list_view(self) -> None: ...
    def details_view(self) -> None: ...
    def edit_view(self) -> None: ...
    def create_view(self) -> None: ...
