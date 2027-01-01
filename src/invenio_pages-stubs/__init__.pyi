# Written by rpte-stubs. Put changes into stubs.toml, not here. 7f176c2fb1328659
from .ext import InvenioPages, InvenioPagesREST
from .records.models import PageList, PageModel

__version__: str

__all__ = ("__version__", "InvenioPages", "InvenioPagesREST", "PageModel", "PageList")
