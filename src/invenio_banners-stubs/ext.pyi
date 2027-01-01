# Written by rpte-stubs. Put changes into stubs.toml, not here. d3330f72ad7af105
from flask.app import Flask
from flask.blueprints import Blueprint as _Blueprint

from .resources import BannerResource
from .services import BannerService

blueprint: _Blueprint

class InvenioBanners(object):
    banners_service: BannerService
    banners_resource: BannerResource

    def __init__(self, app: Flask | None = None) -> None: ...
    def init_app(self, app: Flask) -> None: ...
    def init_config(self, app: Flask) -> None: ...
    def init_services(self, app: Flask) -> None: ...
    def init_resources(self, app: Flask) -> None: ...
