# Written by rpte-stubs. Put changes into stubs.toml, not here. 28a8de6447050bdc
from collections.abc import Callable

from _typeshed import Incomplete
from flask_resources import MarshmallowSerializer
from invenio_rdm_records.contrib.codemeta.processors import CodemetaDumper as CodemetaDumper

from .schema import CodemetaSchema as CodemetaSchema

class CodemetaSerializer(MarshmallowSerializer):
    def __init__(self, **options: Callable[..., Incomplete] | dict[str, bool | int]) -> None: ...
