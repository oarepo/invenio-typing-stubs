# Written by rpte-stubs. Put changes into stubs.toml, not here. 8682210e2a0b8a67
from flask_principal import Identity

from .communities import CommunitiesFixture as CommunitiesFixture
from .records import RecordsFixture as RecordsFixture
from .tasks import create_demo_record as create_demo_record
from .users import UsersFixture as UsersFixture
from .vocabularies import PrioritizedVocabulariesFixtures, VocabulariesFixture

class FixturesEngine:
    _identity: Identity

    def __init__(self, identity: Identity) -> None: ...
    def run(self) -> None: ...
    def add_to(self, fixture: str) -> None: ...

__all__ = ("FixturesEngine", "PrioritizedVocabulariesFixtures", "VocabulariesFixture")
