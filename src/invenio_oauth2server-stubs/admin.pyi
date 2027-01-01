# Written by rpte-stubs. Put changes into stubs.toml, not here. 0efc723055401dd1
from typing import Any

from flask_admin.contrib.sqla import ModelView
from invenio_db import db as db

from .models import Client as Client, Token as Token

def _(x: str) -> str: ...

class ClientView(ModelView):
    can_delete: bool
    can_create: bool
    can_view_details: bool
    column_display_all_relations: bool
    list_all: tuple[str, str, str, str, str]
    column_list: tuple[str, str, str, str, str]
    column_searchable_list: tuple[str, str, str, str, str]
    column_sortable_list: tuple[str, str, str, str, str]
    column_details_list: tuple[str, str, str, str, str]
    column_default_sort: tuple[str, bool]

class TokenView(ModelView):
    can_delete: bool
    can_create: bool
    can_view_details: bool
    list_all: tuple[str, str, str, str, str]
    column_list: tuple[str, str, str, str, str]
    column_searchable_list: tuple[str, str, str, str, str]
    column_sortable_list: tuple[str, str, str, str, str]
    column_details_list: tuple[str, str, str, str, str]

oauth2server_clients_adminview: dict[str, Any]
oauth2server_tokens_adminview: dict[str, Any]

__all__ = ("oauth2server_clients_adminview", "oauth2server_tokens_adminview")
