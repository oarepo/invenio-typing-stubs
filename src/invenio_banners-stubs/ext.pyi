# Written by rpte-stubs. Put changes into stubs.toml, not here. 1ee8832546517bd1
from flask.app import Flask
from flask.blueprints import Blueprint as _Blueprint

from . import config as config
from .resources import BannerResource as BannerResource, BannerResourceConfig as BannerResourceConfig
from .services import BannerService as BannerService, BannerServiceConfig as BannerServiceConfig
from .utils import get_active_banners_for_request as get_active_banners_for_request

blueprint: _Blueprint

class InvenioBanners(object):
    banners_service: BannerService
    banners_resource: BannerResource

    def __init__(self, app: Flask | None = None) -> None: ...
    def init_app(self, app: Flask) -> None: ...
    def init_config(self, app: Flask) -> None: ...
    def init_services(self, app: Flask) -> None: ...
    def init_resources(self, app: Flask) -> None: ...
