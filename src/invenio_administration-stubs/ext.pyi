# Written by rpte-stubs. Put changes into stubs.toml, not here. 26a6928221405cb1
from importlib.metadata import EntryPoint
from typing import Any

from flask.app import Flask
from invenio_administration.views.base import (
    AdminResourceCreateView,
    AdminResourceDetailView,
    AdminResourceEditView,
    AdminResourceListView,
)
from invenio_base.utils import entry_points as entry_points

from . import config as config
from .admin import Administration as Administration
from .error_handlers import register_administration_error_handlers as register_administration_error_handlers
from .views.base import AdminResourceBaseView as AdminResourceBaseView, AdminView as AdminView

class InvenioAdministration:
    entry_point_group: str
    administration: Administration
    view_classes: list[
        tuple[
            type[AdminResourceCreateView | AdminResourceDetailView | AdminResourceEditView | AdminResourceListView], str
        ]
    ]

    def __init__(self, app: Flask | None = None, entry_point_group: str = "invenio_administration.views") -> None: ...
    def init_app(self, app: Flask) -> None: ...
    def load_entry_point_group(self, app: Flask) -> None: ...
    def _load_entry_point(
        self, entry_point: EntryPoint
    ) -> type[AdminResourceCreateView | AdminResourceDetailView | AdminResourceEditView | AdminResourceListView]: ...
    def register_view(
        self, view_class: type[AdminResourceBaseView], extension_name: str, app: Flask, *args: Any, **kwargs: Any
    ) -> None: ...
    def register_resource(self, app: Flask, view_class: type[AdminResourceBaseView], extension_name: str) -> None: ...
    @staticmethod
    def _extract_extension_name(entrypoint_path: str) -> str: ...
    @staticmethod
    def init_config(app: Flask) -> None: ...

def finalize_app(app: Flask) -> None: ...
