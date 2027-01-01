# Written by rpte-stubs. Put changes into stubs.toml, not here. ded1f0b390a51a57
from flask_principal import Identity
from invenio_communities.fixtures.tasks import create_demo_community as create_demo_community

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
