# Written by rpte-stubs. Put changes into stubs.toml, not here. fe0fbd338482fb39
from pathlib import Path

from invenio_access.permissions import system_identity as system_identity
from invenio_db import db as db
from invenio_i18n.proxies import current_i18n as current_i18n
from invenio_pages.proxies import current_pages_service as current_pages_service
from invenio_pages.records.errors import PageNotFoundError as PageNotFoundError
from invenio_rdm_records.fixtures.fixture import FixtureMixin as FixtureMixin

class StaticPages(FixtureMixin):
    _force: bool
    _pages_path: list[Path]
    _supported_languages: list[tuple[str, str]]

    def __init__(
        self, search_paths: list[Path], filename: str, pages_path: list[Path], force: bool = False
    ) -> None: ...
    def load(self) -> None: ...
    def page_data(self, page: str, lang: str) -> str: ...
    def create(self, entry: dict[str, str]) -> None: ...
