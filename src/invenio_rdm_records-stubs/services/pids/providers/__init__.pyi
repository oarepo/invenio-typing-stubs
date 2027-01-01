# Written by rpte-stubs. Put changes into stubs.toml, not here. 0d7a63c25011902d
from .base import PIDProvider
from .crossref import CrossrefClient, CrossrefPIDProvider
from .datacite import DataCiteClient, DataCitePIDProvider
from .external import BlockedPrefixes, ExternalPIDProvider
from .oai import OAIPIDProvider

__all__ = (
    "BlockedPrefixes",
    "CrossrefClient",
    "CrossrefPIDProvider",
    "DataCiteClient",
    "DataCitePIDProvider",
    "ExternalPIDProvider",
    "OAIPIDProvider",
    "PIDProvider",
)
