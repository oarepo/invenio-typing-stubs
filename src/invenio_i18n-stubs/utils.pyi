# Written by rpte-stubs. Put changes into stubs.toml, not here. e217d751a1e62e3b
from collections.abc import Iterator
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Tuple

from invenio_base.utils import entry_points as entry_points
from polib import POFile
from rich_click.rich_context import RichContext
from rich_click.rich_parameter import RichOption

from .translation_utilities.convert import po_to_i18next_json as po_to_i18next_json
from .translation_utilities.discovery import (
    find_all_bundles as find_all_bundles,
    find_js_po_files as find_js_po_files,
    find_package_path as find_package_path,
    package_name_to_module_name as package_name_to_module_name,
)

TRANSIFEX_CONFIG_TEMPLATE: str

Echo = Optional[Callable[[str], None]]
LocaleMessages = Dict[str, str]
PackageTranslations = Dict[str, LocaleMessages]
TranslationsByLang = Dict[str, PackageTranslations]
SourceList = List[str]
PackageSources = Dict[str, Dict[str, SourceList]]
TranslationSources = Dict[str, PackageSources]

def _echo(message: str, echo: Echo, **kwargs: Any) -> None: ...
def convert_to_list(_: RichContext, __: RichOption, value: tuple[str]) -> list[str]: ...
def ensure_parent_directory(_: RichContext, __: RichOption, value: Path) -> Path: ...
def source_translation_files(
    input_directory: Path,
) -> Iterator[tuple[str, dict[str, dict[str, str] | dict[str, str | dict[str, list[str]]]]]]: ...
def calculate_target_packages(
    exceptional_package_names: dict[str, str], entrypoint_group: str, language: str
) -> dict[str, Path]: ...
def create_transifex_configuration(temporary_cache: Path, js_resources: dict[str, str]) -> None: ...
def fetch_translations_from_transifex(
    token: str, temporary_cache: Path, languages: str, js_resources: dict[str, str]
) -> None: ...
def map_to_i18next_style(po_file: POFile) -> dict[str, str]: ...
def distribute_js_translations_from_directory(
    input_directory: Path, entrypoint_group: str = "invenio_assets.webpack"
) -> list[tuple[str, str, Path | None, bool]]: ...
def collect_js_package_translations(
    packages: list[str], *, echo: Echo = None
) -> tuple[TranslationsByLang, TranslationSources]: ...
def _add_package_locale_translations(
    package_name: str,
    locale: str,
    po_path: Path,
    translations_by_language: TranslationsByLang,
    translation_sources: TranslationSources,
    echo: Echo,
) -> None: ...
def merge_js_translations(
    target: PackageTranslations,
    source: PackageTranslations,
    sources_metadata: Optional[PackageSources] = None,
    source_type: str = "unknown",
) -> None: ...
def collect_bundle_js_translations(*, echo: Echo = None) -> TranslationsByLang: ...
def collect_instance_js_translations(app_root_path: Path, *, echo: Echo = None) -> TranslationsByLang: ...
def merge_bundle_js_layers(
    translations_by_language: TranslationsByLang, translation_sources: TranslationSources, *, echo: Echo = None
) -> None: ...
def merge_instance_js_layers(
    app_root_path: Path,
    translations_by_language: TranslationsByLang,
    translation_sources: TranslationSources,
    *,
    echo: Echo = None,
) -> None: ...
def write_js_translation_outputs(
    translations_by_language: TranslationsByLang,
    translation_sources: TranslationSources,
    output_directory: Path,
    *,
    echo: Echo = None,
) -> list[Path]: ...
def _load_locale_json(json_file: Path, echo: Echo, context: str) -> Optional[dict]: ...
def _add_metadata_block(
    locale: str, translations: PackageTranslations, translation_sources: TranslationSources, *, echo: Echo
) -> dict[str, dict[str, str]]: ...
def has_translation_key(po_path: Path, msgid: str, match_prefix: bool) -> bool: ...
def update_po_file(
    po_path: Path, msgid: str, msgstr: str, match_prefix: bool = False
) -> Tuple[bool, bool, int, Optional[str]]: ...
