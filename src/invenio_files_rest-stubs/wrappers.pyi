# Written by rpte-stubs. Put changes into stubs.toml, not here. 4f345a113802b3c4
from flask.wrappers import Request as RequestBase

from .formparser import FormDataParser as FormDataParser

class Request(RequestBase):
    form_data_parser_class: type[FormDataParser]
