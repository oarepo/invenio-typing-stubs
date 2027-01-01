# Written by rpte-stubs. Put changes into stubs.toml, not here. fdcf2471166a1ad8
from functools import partial
from typing import Any

from invenio_search_ui.searchconfig import search_app_config as search_app_config

def search_app_context() -> dict[str, partial[dict[str, Any]]]: ...
