# Written by rpte-stubs. Put changes into stubs.toml, not here. e3e39794abed4601
from collections.abc import Callable

from _typeshed import Incomplete
from flask_resources import BaseListSchema as BaseListSchema, MarshmallowSerializer as MarshmallowSerializer
from flask_resources.serializers import SimpleSerializer as SimpleSerializer

from .schema import CFFSchema as CFFSchema

class CFFSerializer(MarshmallowSerializer):
    def __init__(self, **options: Callable[..., Incomplete] | dict[str, bool | int]) -> None: ...
