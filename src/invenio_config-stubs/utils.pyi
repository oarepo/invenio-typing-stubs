# Written by rpte-stubs. Put changes into stubs.toml, not here. 219c689fd9481d9b
from collections.abc import Callable
from typing import Any

from _typeshed import Incomplete

from .default import InvenioConfigDefault as InvenioConfigDefault
from .entrypoint import InvenioConfigEntryPointModule as InvenioConfigEntryPointModule
from .env import InvenioConfigEnvironment as InvenioConfigEnvironment
from .folder import InvenioConfigInstanceFolder as InvenioConfigInstanceFolder
from .module import InvenioConfigModule as InvenioConfigModule

def create_config_loader(config: type[Incomplete] | None = None, env_prefix: str = "APP") -> Callable[..., None]: ...
def create_conf_loader(*args: Any, **kwargs: Any) -> Callable[..., None]: ...
