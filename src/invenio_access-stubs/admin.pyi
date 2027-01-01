# Written by rpte-stubs. Put changes into stubs.toml, not here. a5f851052e9e403d
from typing import Any

from flask_admin.contrib.sqla import ModelView
from invenio_accounts.datastore import SessionAwareSQLAlchemyUserDatastore
from werkzeug.local import LocalProxy
from wtforms.fields.choices import SelectField as _SelectField

from .models import ActionRoles as ActionRoles, ActionSystemRoles as ActionSystemRoles, ActionUsers as ActionUsers
from .proxies import current_access as current_access

type _JSON = dict[str, Any]

_datastore: SessionAwareSQLAlchemyUserDatastore

def _(x: str) -> str: ...

class ActionUsersView(ModelView):
    can_view_details: bool
    list_all: tuple[str, str, str, str, str]
    column_list: tuple[str, str, str, str, str]
    column_default_sort: tuple[str, bool]
    column_labels: _JSON
    column_filters: tuple[str, str, str, str, str]
    form_columns: tuple[str, str, str, str]
    form_args: dict[str, dict[str, LocalProxy]]
    form_overrides: dict[str, type[_SelectField]]

class ActionRolesView(ModelView):
    can_view_details: bool
    list_all: tuple[str, str, str, str]
    column_list: tuple[str, str, str, str]
    column_filters: tuple[str, str, str, str]
    columns_sortable_list: tuple[str, str, str, str]
    columns_searchable_list: tuple[str, str, str, str]
    column_display_all_relations: bool
    column_labels: _JSON
    form_columns: tuple[str, str, str, str]
    form_args: dict[str, dict[str, LocalProxy]]
    form_overrides: dict[str, type[_SelectField]]

class ActionSystemRolesView(ModelView):
    can_view_details: bool
    list_all: tuple[str, str, str, str]
    column_list: tuple[str, str, str, str]
    column_filters: tuple[str, str, str, str]
    columns_sortable_list: tuple[str, str, str, str]
    columns_searchable_list: tuple[str, str, str, str]
    column_display_all_relations: bool
    column_labels: _JSON
    form_args: dict[str, dict[str, LocalProxy]]
    form_columns: tuple[str, str, str, str]
    form_overrides: dict[str, type[_SelectField]]

action_roles_adminview: dict[str, str | type[ActionRolesView | ActionRoles]]
action_users_adminview: dict[str, str | type[ActionUsersView | ActionUsers]]
action_system_roles_adminview: dict[str, str | type[ActionSystemRolesView | ActionSystemRoles]]

__all__ = ("action_roles_adminview", "action_system_roles_adminview", "action_users_adminview")
