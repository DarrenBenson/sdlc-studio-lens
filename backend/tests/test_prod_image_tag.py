"""BG-01M46B27: the production compose image tracks the package version.

CI runs this file with the rest of the backend suite, so a tag that drifts
from backend/pyproject.toml fails the backend job.
"""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def test_prod_compose_tag_matches_package_version() -> None:
    compose = (ROOT / "docker-compose.prod.yml").read_text(encoding="utf-8")
    pyproject = (ROOT / "backend" / "pyproject.toml").read_text(encoding="utf-8")
    version = re.search(r'(?m)^version = "([^"]+)"', pyproject)
    image = re.search(r"(?m)^\s*image:\s*(\S+)", compose)
    assert version is not None
    assert image is not None
    line = image.group(1)
    package = version.group(1)
    assert "0.1.0-alpha.1" not in compose
    assert package in line or ("${" in line and package in compose)
