# Written by rpte-stubs. Put changes into stubs.toml, not here. 6382828ce1eede9c
from functools import partial
from typing import Any, Literal, overload

from flask_principal import ActionNeed as ActionNeed, Need

from .permissions import ParameterizedActionNeed as ParameterizedActionNeed

@overload
def action_factory(name: str, parameter: Literal[True]) -> partial[Any]: ...
@overload
def action_factory(name: str, parameter: Literal[False] = False) -> Need: ...
