# Written by rpte-stubs. Put changes into stubs.toml, not here. e50a9c7b6d247a4f
from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional

from polib import POFile

from .convert import po_to_i18next_json as po_to_i18next_json
from .discovery import (
    find_package_path as find_package_path,
    find_po_files as find_po_files,
    package_name_to_module_name as package_name_to_module_name,
)
from .io import write_json_file as write_json_file

@dataclass
class Message:
    msgid: str
    text: str

@dataclass
class TranslationBundle:
    locale: str
    messages: list[Message] = field(default_factory=list)

@dataclass
class PackageTranslation:
    package_name: str
    translation_bundles: list[TranslationBundle] = field(default_factory=list)

    def add(self, locale: str, po_file: POFile) -> None: ...
    def get_translation_bundle(self, locale: str) -> Optional[TranslationBundle]: ...

def build_global_translation_bundle(
    locale: str, package_translations: list[PackageTranslation]
) -> dict[str, dict[str, str]]: ...
def get_package_translations(package_name: str, locales: Optional[list[str]] = None) -> PackageTranslation: ...
def collect_translations(packages: list[str], locales: Optional[list[str]] = None) -> list[PackageTranslation]: ...
def write_translations_to_json(
    collected_data: list[PackageTranslation],
    output_file: Path,
    locales: list[str],
    write_package_wise_too: bool = False,
) -> None: ...
