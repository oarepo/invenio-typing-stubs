# Written by rpte-stubs. Put changes into stubs.toml, not here. edc4a1c3b52c800a
from flask.app import Flask
from flask_principal import identity_loaded as identity_loaded
from invenio_accounts.signals import datastore_post_commit as datastore_post_commit
from invenio_base.utils import load_or_import_from_config as load_or_import_from_config
from invenio_communities.cache.redis import IdentityRedisCache
from invenio_communities.communities import (
    CommunityFileServiceConfig as CommunityFileServiceConfig,
    CommunityResource as CommunityResource,
    CommunityResourceConfig as CommunityResourceConfig,
    CommunityService as CommunityService,
    CommunityServiceConfig as CommunityServiceConfig,
)
from invenio_communities.members import (
    MemberResource as MemberResource,
    MemberResourceConfig as MemberResourceConfig,
    MemberService as MemberService,
    MemberServiceConfig as MemberServiceConfig,
)
from invenio_communities.subcommunities import (
    SubCommunityResource as SubCommunityResource,
    SubCommunityResourceConfig as SubCommunityResourceConfig,
    SubCommunityService as SubCommunityService,
    SubCommunityServiceConfig as SubCommunityServiceConfig,
)
from invenio_i18n import lazy_gettext as _
from invenio_records_resources.services import FileService as FileService

from . import config as config
from .cache.cache import IdentityCache as IdentityCache
from .roles import RoleRegistry as RoleRegistry
from .utils import load_community_needs as load_community_needs, on_datastore_post_commit as on_datastore_post_commit
from .views.ui import (
    _has_about_page_content as _has_about_page_content,
    _has_curation_policy_page_content as _has_curation_policy_page_content,
    _show_create_community_link as _show_create_community_link,
)

class InvenioCommunities(object):
    roles_registry: RoleRegistry
    service: CommunityService
    subcommunity_service: SubCommunityService
    communities_resource: CommunityResource
    members_resource: MemberResource
    subcommunities_resource: SubCommunityResource
    cache: IdentityRedisCache

    def __init__(self, app: Flask | None = None) -> None: ...
    def init_app(self, app: Flask) -> None: ...
    def init_config(self, app: Flask) -> None: ...
    def init_services(self, app: Flask) -> None: ...
    def init_resource(self, app: Flask) -> None: ...
    def init_hooks(self, app: Flask) -> None: ...
    def cache_handler(self, app: Flask) -> IdentityRedisCache: ...
    def init_cache(self, app: Flask) -> None: ...

def api_finalize_app(app: Flask) -> None: ...
def finalize_app(app: Flask) -> None: ...
def register_menus(app: Flask) -> None: ...
def init(app: Flask) -> None: ...
