# Written by rpte-stubs. Put changes into stubs.toml, not here. b6e64c0fec39c438
from typing import Any

from _typeshed import Incomplete
from flask_admin.actions import action
from flask_admin.contrib.sqla import ModelView
from flask_babel.speaklater import LazyString
from invenio_accounts.datastore import SessionAwareSQLAlchemyUserDatastore
from invenio_db import db as db
from invenio_i18n import gettext as _, lazy_gettext as lazy_gettext
from sqlalchemy.orm.attributes import InstrumentedAttribute, QueryableAttribute
from wtforms.fields.core import UnboundField
from wtforms.form import Form

from .cli import commit as commit
from .models import Role as Role, SessionActivity as SessionActivity, User as User, UserIdentity as UserIdentity
from .sessions import delete_session as delete_session

type _JSON = dict[str, Any]

_datastore: SessionAwareSQLAlchemyUserDatastore

def _generate_password(length: int = 12) -> str: ...

class UserView(ModelView):
    filter_converter: Incomplete
    can_view_details: bool
    can_delete: bool
    list_all: tuple[str, str, str, str]
    column_list: tuple[str, str, str, str]
    column_searchable_list: tuple[str, str, str, str]
    column_sortable_list: tuple[str, str, str, str]
    column_details_list: tuple[str, str, str, str]
    form_columns: tuple[str, str, str, str, str]
    form_args: dict[str, dict[str, Any]]
    form_extra_fields: dict[str, UnboundField]
    column_filters: tuple[str, str, str, str]
    column_default_sort: tuple[str, bool]

    def on_model_change(self, form: Form, User: User, is_created: bool) -> None: ...
    def after_model_change(self, form: Form, User: User, is_created: bool) -> None: ...
    @action(
        "inactivate", lazy_gettext("Inactivate"), lazy_gettext("Are you sure you want to inactivate selected users?")
    )
    def action_inactivate(self, ids: list[str]) -> None: ...
    @action("activate", lazy_gettext("Activate"), lazy_gettext("Are you sure you want to activate selected users?"))
    def action_activate(self, ids: list[str]) -> None: ...

class RoleView(ModelView):
    filter_converter: Incomplete
    can_view_details: bool
    list_all: tuple[str, str, str]
    column_list: tuple[str, str, str]
    column_searchable_list: tuple[str, str, str]
    column_filters: tuple[str, str, str]
    column_details_list: tuple[str, str, str]
    columns_sortable_list: tuple[str, str, str]
    form_columns: tuple[str, str, str]
    user_loader: Incomplete
    form_extra_fields: dict[str, UnboundField]
    form_ajax_refs: dict[str, Incomplete]

class SessionActivityView(ModelView):
    filter_converter: Incomplete
    can_view_details: bool
    can_create: bool
    can_edit: bool
    list_all: tuple[str, str, str, str]
    column_labels: _JSON
    column_list: tuple[str, str, str, str]
    column_filters: tuple[str, str, str, str]
    column_sortable_list: tuple[str, str, str, str]
    form_ajax_refs: dict[str, dict[str, tuple[InstrumentedAttribute, QueryableAttribute]]]

    def delete_model(self, model: SessionActivity) -> None: ...
    @action(
        "delete",
        lazy_gettext("Delete selected sessions"),
        lazy_gettext("Are you sure you want to delete selected sessions?"),
    )
    def action_delete(self, ids: list[str]) -> None: ...

class UserIdentityView(ModelView):
    filter_converter: Incomplete
    can_view_details: bool
    can_create: bool
    column_list: tuple[str, str, str, str]
    column_searchable_list: tuple[str, str, str, str]
    column_sortable_list: tuple[str, str, str, str]
    column_filters: tuple[str, str, str, str]
    column_labels: _JSON

session_adminview: dict[str, LazyString | type[SessionActivityView | SessionActivity]]
user_adminview: dict[str, LazyString | type[UserView | User]]
role_adminview: dict[str, LazyString | type[RoleView | Role]]
user_identity_adminview: dict[str, LazyString | type[UserIdentityView | UserIdentity]]

__all__ = (
    "role_adminview",
    "RoleView",
    "session_adminview",
    "SessionActivityView",
    "user_adminview",
    "user_identity_adminview",
    "UserView",
)
