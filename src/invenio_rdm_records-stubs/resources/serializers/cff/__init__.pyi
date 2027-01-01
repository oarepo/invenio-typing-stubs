# Written by rpte-stubs. Put changes into stubs.toml, not here. f0bcb25090f41bc3
from collections.abc import Callable

from _typeshed import Incomplete
from flask_resources import MarshmallowSerializer

from .schema import CFFSchema as CFFSchema

class CFFSerializer(MarshmallowSerializer):
    def __init__(self, **options: Callable[..., Incomplete] | dict[str, bool | int]) -> None: ...
