# Written by rpte-stubs. Put changes into stubs.toml, not here. 6b73f96c8f6ffbaf
from collections.abc import Callable

from flask.wrappers import Response
from invenio_communities.communities.resources.serializer import UICommunityJSONSerializer as UICommunityJSONSerializer
from invenio_communities.proxies import current_communities as current_communities

def pass_community(
    serialize: bool,
) -> Callable[
    [Callable[..., str | Response | tuple[str, int, dict[str, str]]]],
    Callable[..., str | Response | tuple[str, int, dict[str, str]]],
]: ...
def warn_deprecation(deprecated_route: str, new_route: str) -> Callable[[Callable[..., str]], Callable[..., str]]: ...
