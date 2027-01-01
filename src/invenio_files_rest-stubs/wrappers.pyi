# Written by rpte-stubs. Put changes into stubs.toml, not here. cec6c15fd72157eb
from flask.wrappers import Request as RequestBase

from .formparser import FormDataParser

class Request(RequestBase):
    form_data_parser_class: type[FormDataParser]
