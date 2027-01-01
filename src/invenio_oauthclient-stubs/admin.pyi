# Written by rpte-stubs. Put changes into stubs.toml, not here. 425b6d40142cc625
from flask_admin.contrib.sqla import ModelView
from invenio_accounts.admin import user_identity_adminview
from invenio_i18n import gettext as _

from .models import RemoteAccount as RemoteAccount, RemoteToken as RemoteToken

class RemoteAccountView(ModelView):
    can_view_details: bool
    column_list: tuple[str, str, str, str, str]
    remote_account_columns: tuple[str, str, str, str]
    column_searchable_list: tuple[str, str, str, str]
    column_sortable_list: tuple[str, str, str, str]
    column_filters: tuple[str, str, str]
    column_default_sort: tuple[str, bool]
    column_display_all_relations: bool
    inline_models: tuple[type[RemoteToken]]

    @property
    def column_labels(self) -> dict[str, str]: ...

class RemoteTokenView(ModelView):
    can_view_details: bool
    column_list: tuple[str, str]
    column_searchable_list: tuple[str, str]
    column_sortable_list: tuple[str, str]
    column_filters: tuple[str, str]
    form_columns: tuple[str, str]

    @property
    def column_labels(self) -> dict[str, str]: ...

remote_account_adminview: dict[str, str | type[RemoteAccountView | RemoteAccount]]
remote_token_adminview: dict[str, str | type[RemoteTokenView | RemoteToken]]

__all__ = ("remote_account_adminview", "remote_token_adminview", "user_identity_adminview")
