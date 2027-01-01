# Written by rpte-stubs. Put changes into stubs.toml, not here. f03d3573b8263b90
from invenio_rdm_records.fixtures.fixture import FixtureMixin

class OAICustomSets(FixtureMixin):
    def create(self, entry: dict[str, str]) -> None: ...
