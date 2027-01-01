# Written by rpte-stubs. Put changes into stubs.toml, not here. e35e3ce863e7e503
import logging
from logging import LogRecord

class AddRequestIdFilter(logging.Filter):
    def filter(self, record: LogRecord) -> bool: ...

add_request_id_filter: AddRequestIdFilter
