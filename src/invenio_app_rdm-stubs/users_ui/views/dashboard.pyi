# Written by rpte-stubs. Put changes into stubs.toml, not here. f876c1389ae121eb
from flask_login import login_required
from invenio_communities.proxies import current_communities as current_communities
from invenio_users_resources.proxies import current_user_resources as current_user_resources

from ...records_ui.views.deposits import get_search_url as get_search_url

@login_required
def uploads() -> str: ...
@login_required
def requests() -> str: ...
@login_required
def communities() -> str: ...
