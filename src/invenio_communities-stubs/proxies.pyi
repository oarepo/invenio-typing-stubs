# Written by rpte-stubs. Put changes into stubs.toml, not here. 7030cd8311526859
from invenio_communities.cache.redis import IdentityRedisCache
from invenio_communities.ext import InvenioCommunities
from invenio_communities.roles import RoleRegistry

current_communities: InvenioCommunities
current_roles: RoleRegistry
current_identities_cache: IdentityRedisCache
