# Written by rpte-stubs. Put changes into stubs.toml, not here. 7cc182cc22c60b0a
from polib import POFile

from .discovery import package_name_to_module_name as package_name_to_module_name

def po_to_i18next_json(po_file: POFile, package_name: str) -> dict[str, str]: ...
