# Written by rpte-stubs. Put changes into stubs.toml, not here. 666717cc6d969893
from typing import Self

from _typeshed import Incomplete

class DeserializerMixin:
    def deserialize(self, data: Incomplete) -> Incomplete: ...

class LoaderMixin:
    def post_load(data, **kwargs: Incomplete) -> Self: ...
    def pre_load(data, **kwargs: Incomplete) -> Self: ...
