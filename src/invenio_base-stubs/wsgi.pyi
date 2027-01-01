# Written by rpte-stubs. Put changes into stubs.toml, not here. 508466893648ed56
from collections.abc import Callable
from types import MethodType

from flask.app import Flask
from werkzeug.middleware.dispatcher import DispatcherMiddleware as _DispatcherMiddleware
from werkzeug.middleware.proxy_fix import ProxyFix as _ProxyFix

WERKZEUG_GTE_014: bool

def create_wsgi_factory(mounts_factories: dict[str, Callable[..., Flask]]) -> Callable[..., _DispatcherMiddleware]: ...
def wsgi_proxyfix(
    factory: Callable[..., _DispatcherMiddleware] | None = None,
) -> Callable[..., MethodType | _DispatcherMiddleware | _ProxyFix]: ...
