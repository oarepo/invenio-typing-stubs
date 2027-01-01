# Written by rpte-stubs. Put changes into stubs.toml, not here. 52bf2f563aa29c84
from collections.abc import Callable
from typing import Any

def groups_enabled(group_subject_type: str, **kwargs: Any) -> Callable[[Callable[..., Any]], Callable[..., Any]]: ...
