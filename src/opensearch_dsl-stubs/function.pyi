# Written by rpte-stubs. Put changes into stubs.toml, not here. 5b58504c85d9dc6d
from collections.abc import Mapping
from typing import Any

from _typeshed import Incomplete

from .utils import DslBase as DslBase

def SF(name_or_sf: Incomplete, **params: Any) -> Incomplete: ...

class ScoreFunction(DslBase):
    _type_name: str
    _type_shortcut: Incomplete
    _param_defs: Mapping[str, Mapping[str, bool | str]]
    name: str | None

    def to_dict(self) -> Incomplete: ...

class ScriptScore(ScoreFunction):
    name: str

class BoostFactor(ScoreFunction):
    name: str

    def to_dict(self) -> Incomplete: ...

class RandomScore(ScoreFunction):
    name: str

class FieldValueFactor(ScoreFunction):
    name: str

class Linear(ScoreFunction):
    name: str

class Gauss(ScoreFunction):
    name: str

class Exp(ScoreFunction):
    name: str
