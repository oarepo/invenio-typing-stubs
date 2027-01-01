# Written by rpte-stubs. Put changes into stubs.toml, not here. 041fc1d9afd25618
from invenio_access.permissions import system_identity as system_identity
from invenio_rdm_records.fixtures.fixture import FixtureMixin as FixtureMixin
from invenio_rdm_records.proxies import current_oaipmh_server_service as current_oaipmh_server_service

class OAICustomSets(FixtureMixin):
    def create(self, entry: dict[str, str]) -> None: ...
