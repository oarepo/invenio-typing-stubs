# Written by rpte-stubs. Put changes into stubs.toml, not here. 5493e21cf1747c8c
from contextlib import AbstractContextManager
from typing import Any

def module(name: str) -> AbstractContextManager[None]: ...

rule: dict[str, Any]

type PerSubclass[T] = T

def keep_in_unions[T](c: type[T]) -> type[T]: ...
