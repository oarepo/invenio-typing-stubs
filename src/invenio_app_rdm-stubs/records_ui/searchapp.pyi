# Written by rpte-stubs. Put changes into stubs.toml, not here. c614dd45ceefae85
from functools import partial
from typing import Any

from invenio_rdm_records.requests import (
    CommunityInclusion as CommunityInclusion,
    CommunitySubmission as CommunitySubmission,
)
from invenio_search_ui.searchconfig import search_app_config as search_app_config

def search_app_context() -> dict[str, partial[dict[str, Any]]]: ...
