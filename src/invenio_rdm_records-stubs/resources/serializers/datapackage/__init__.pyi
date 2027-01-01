# Written by rpte-stubs. Put changes into stubs.toml, not here. 3748ad281ad531cc
from collections.abc import Callable
from typing import Any

from _typeshed import Incomplete
from flask_resources import MarshmallowSerializer

from .schema import DataPackageSchema as DataPackageSchema

type _JSON = dict[str, Any]

class DataPackageSerializer(MarshmallowSerializer):
    def __init__(
        self, **options: _JSON | dict[str, Any] | None | Callable[..., Incomplete] | dict[str, bool | int]
    ) -> None: ...
