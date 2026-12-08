"""models.py resolves the server's IANA zone at import time. Windows ships no tz database, so
the package must pull in tzdata there - otherwise every command fails with
ZoneInfoNotFoundError before it starts."""

from __future__ import annotations

import zoneinfo
from collections.abc import Iterator
from importlib.metadata import requires

import pytest
from packaging.requirements import Requirement


def test_tzdata_is_a_dependency_on_windows() -> None:
    tzdata = [
        Requirement(spec)
        for spec in requires("studyatrium-mcp") or []
        if Requirement(spec).name == "tzdata"
    ]
    assert tzdata, "studyatrium-mcp must declare tzdata"
    assert all(r.marker is None or r.marker.evaluate({"sys_platform": "win32"}) for r in tzdata)


@pytest.fixture
def no_system_tz_database() -> Iterator[None]:
    """Hide the OS tz database, as on Windows, so only the tzdata package can answer."""
    zoneinfo.reset_tzpath(to=[])
    zoneinfo.ZoneInfo.clear_cache()
    try:
        yield
    finally:
        zoneinfo.reset_tzpath()
        zoneinfo.ZoneInfo.clear_cache()


@pytest.mark.usefixtures("no_system_tz_database")
def test_server_zone_resolves_from_tzdata_alone() -> None:
    assert zoneinfo.ZoneInfo("Europe/Berlin").key == "Europe/Berlin"
