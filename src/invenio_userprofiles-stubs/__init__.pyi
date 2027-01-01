# Written by rpte-stubs. Put changes into stubs.toml, not here. 109ca4afd09f460c
from .api import current_userprofile
from .ext import InvenioUserProfiles
from .models import UserProfile, UserProfileProxy

__version__: str

__all__ = ("__version__", "current_userprofile", "InvenioUserProfiles", "UserProfile", "UserProfileProxy")
