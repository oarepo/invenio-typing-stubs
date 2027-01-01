import shutil
import subprocess
import sys

import pytest


@pytest.mark.parametrize(
    "pkg",
    [
        "src/flask_principal-stubs",
        "src/invenio_audit_logs-stubs",
        "src/invenio_communities-stubs",
        "src/invenio_db-stubs",
        "src/invenio_drafts_resources-stubs",
        "src/invenio_records_permissions-stubs",
        "src/invenio_records_resources-stubs",
        "src/invenio_records-stubs",
        "src/invenio_requests-stubs",
        "src/invenio_vocabularies-stubs",
        "src/invenio_pidstore-stubs",
        "src/invenio_search-stubs",
        "src/flask_resources-stubs",
        "src/invenio_jsonschemas-stubs",
    ],
)
def test_mypy_for_each_package(pkg):
    """Run mypy for each package."""

    shutil.rmtree(".mypy_cache", ignore_errors=True)

    subprocess.check_call(
        [
            sys.executable,
            "-m",
            "mypy",
            "--check-untyped-defs",
            t            pkg,
        ],
        stdout=sys.stdout,
        stderr=sys.stderr,
    )
