# Written by rpte-stubs. Put changes into stubs.toml, not here. 30abb8ca2f64a507
import jsonresolver
from werkzeug.routing.map import Map

@jsonresolver.hookimpl
def jsonresolver_loader(url_map: Map) -> None: ...
