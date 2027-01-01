# Written by rpte-stubs. Put changes into stubs.toml, not here. eead3b1c667d53c2
from invenio_vocabularies.resources.resource import VocabulariesResource
from invenio_vocabularies.services.service import VocabulariesService
from werkzeug.local import LocalProxy

def _ext_proxy(attr: str) -> LocalProxy: ...

current_service: VocabulariesService
current_resource: VocabulariesResource
