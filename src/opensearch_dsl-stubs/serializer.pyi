# Written by rpte-stubs. Put changes into stubs.toml, not here. c8a19a7d9f79f8c2
from _typeshed import Incomplete
from opensearchpy.serializer import JSONSerializer

from .utils import AttrList as AttrList

class AttrJSONSerializer(JSONSerializer):
    def default(self, data: Incomplete) -> Incomplete: ...

serializer: AttrJSONSerializer
