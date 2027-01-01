# Written by rpte-stubs. Put changes into stubs.toml, not here. 64aac885ada0848b
from pathlib import Path
from typing import Optional

from flask.cli import with_appcontext
from rich_click import STRING, Path as ClickPath, group, option

from .translation_utilities.collect import (
    collect_translations as collect_translations,
    write_translations_to_json as write_translations_to_json,
)
from .translation_utilities.convert import po_to_i18next_json as po_to_i18next_json
from .translation_utilities.discovery import (
    find_all_packages_with_translations as find_all_packages_with_translations,
    find_bundle_path as find_bundle_path,
    find_bundle_po_file as find_bundle_po_file,
    find_js_po_files as find_js_po_files,
    find_package_path as find_package_path,
    find_po_files as find_po_files,
)
from .translation_utilities.validate import (
    validate_translations as validate_translations,
    write_validation_report as write_validation_report,
)
from .utils import (
    collect_js_package_translations as collect_js_package_translations,
    convert_to_list as convert_to_list,
    distribute_js_translations_from_directory as distribute_js_translations_from_directory,
    ensure_parent_directory as ensure_parent_directory,
    fetch_translations_from_transifex as fetch_translations_from_transifex,
    has_translation_key as has_translation_key,
    map_to_i18next_style as map_to_i18next_style,
    merge_bundle_js_layers as merge_bundle_js_layers,
    merge_instance_js_layers as merge_instance_js_layers,
    update_po_file as update_po_file,
    write_js_translation_outputs as write_js_translation_outputs,
)

@group()
@with_appcontext
def i18n() -> None: ...
@i18n.group("js-translation")
def js_translation() -> None: ...
@i18n.command("build-translations")
@option(
    "--packages",
    "-p",
    multiple=True,
    callback=convert_to_list,
    help="Packages to include. Can be specified multiple times.",
)
@option("--all-packages", is_flag=True, help="Collect from all invenio_* packages")
@option("--all-locales", is_flag=True, help="Use all languages")
@option("--locale", "-l", "locales", multiple=True, callback=convert_to_list, help="Languages to include")
@option("--prefix", type=STRING, default="invenio_")
@option(
    "--path-to-global-pot",
    "output_file",
    required=True,
    type=ClickPath(dir_okay=False, file_okay=True, writable=True, path_type=Path),
    callback=ensure_parent_directory,
    help="Output file path for the JSON translations file.",
)
@option(
    "--write-package-wise-too",
    is_flag=True,
    default=False,
    help="Also write per-package JSON files alongside the global file.",
)
def build_translations(
    packages: Optional[list[str]],
    locales: Optional[list[str]],
    prefix: str,
    output_file: Path,
    *,
    all_packages: bool,
    all_locales: bool,
    write_package_wise_too: bool,
) -> None: ...
@i18n.command("validate-translations")
@option(
    "--packages",
    "-p",
    multiple=True,
    callback=convert_to_list,
    help="Packages to validate. Can be specified multiple times.",
)
@option("--all-packages", "--global", is_flag=True, help="Validate all invenio_* packages")
@option(
    "--languages",
    "-l",
    "locales",
    multiple=True,
    callback=convert_to_list,
    help="Languages to validate (e.g., 'de', 'sv'). Can be specified multiple times. If not provided, validates all languages.",
)
@option(
    "--output-directory",
    "-o",
    type=ClickPath(exists=False, file_okay=False, dir_okay=True, writable=True, path_type=Path),
    default=None,
    help="Directory for validation report. Default: ./i18n-collected",
)
def cmd_validate_translations(
    packages: Optional[list[str]], all_packages: bool, locales: Optional[list[str]], output_directory: Optional[Path]
) -> None: ...
@i18n.command("update-translation")
@option("--package", "-p", help="Package name like 'invenio-app-rdm'")
@option("--bundle", "-b", help="Bundle name like 'invenio-translations-de'")
@option("--locale", "-l", required=True, help="Language code like 'de' or 'fr'")
@option("--msgid", required=True, help="Original English text (or prefix if --prefix is used)")
@option("--msgstr", required=True, help="New translation")
@option("--prefix", is_flag=True, help="Match msgid by prefix instead of exact match")
def update_translation(
    package: str | None, bundle: str | None, locale: str, msgid: str, msgstr: str, prefix: bool
) -> None: ...
@js_translation.command("build")
@option(
    "--packages",
    "-p",
    multiple=True,
    callback=convert_to_list,
    help="Packages to build. Can be specified multiple times.",
)
@option("--all-packages", "--global", is_flag=True, help="Build JavaScript translations for all invenio_* packages")
@option(
    "--output-directory",
    "-o",
    type=ClickPath(exists=False, file_okay=False, dir_okay=True, writable=True, path_type=Path),
    default=Path.cwd() / "js-translations",
    help="Directory for temporary JSON files. Default: ./js-translations",
)
def build_js_translations(packages: Optional[list[str]], all_packages: bool, output_directory: Path) -> None: ...
@js_translation.command("distribute")
@option(
    "-i",
    "--input-directory",
    required=True,
    type=ClickPath(exists=True, file_okay=False, dir_okay=True, writable=False, path_type=Path),
    help="Input directory for translations in JSON format.",
)
def distribute_js_translations(input_directory: Path) -> None: ...
@js_translation.command("update")
@option("--package", "-p", required=True, help="Package name like 'invenio-app-rdm'")
@option("--locale", "-l", required=True, help="Language code like 'de' or 'fr'")
@option("--msgid", required=True, help="Original English text (or prefix if --prefix is used)")
@option("--msgstr", required=True, help="New translation")
@option("--prefix", is_flag=True, help="Match msgid by prefix instead of exact match")
def update_js_translation(package: str, locale: str, msgid: str, msgstr: str, prefix: bool) -> None: ...
@i18n.command("fetch-from-transifex")
@option("--token", "-t", required=True, help="API token for your Transifex account.")
@option(
    "--languages",
    "-l",
    required=True,
    help="Languages you want to download translations for. One or multiple comma separated values, e.g. 'de,en,fr'.",
)
@option(
    "--output-directory",
    "-o",
    required=True,
    type=ClickPath(exists=True, file_okay=False, dir_okay=True, writable=True, path_type=Path),
    help="Directory to which collected translations in JSON format should be written.",
)
def fetch_from_transifex(token: str, languages: str, output_directory: Path) -> None: ...
