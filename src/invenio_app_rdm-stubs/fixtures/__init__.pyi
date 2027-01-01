# Written by rpte-stubs. Put changes into stubs.toml, not here. f67e8e1d532edad6
from .oai_sets import OAICustomSets as OAICustomSets
from .pages import StaticPages as StaticPages

class Pages:
    def run(self, force: bool = False) -> None: ...

class FixturesEngine:
    def run(self) -> None: ...
