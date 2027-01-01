# Written by rpte-stubs. Put changes into stubs.toml, not here. 08f27ab076ccf17d
from pathlib import Path

from invenio_rdm_records.fixtures.fixture import FixtureMixin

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
