from __future__ import annotations


def range_json(sln: int, sch: int, eln: int = None, ech: int = None):
    raise NotImplementedError


def diagnostic_json(sln: int, sch: int, eln: int, ech: int, msg: str, sev: int):
    raise NotImplementedError


def uri_json(uri: str, sln: int, sch: int, eln: int = None, ech: int = None):
    raise NotImplementedError


def location_json(uri: str, sln: int, sch: int, eln: int = None, ech: int = None):
    raise NotImplementedError


def symbol_json(
    name: str,
    kind: int,
    uri: str,
    sln: int,
    sch: int,
    eln: int = None,
    ech: int = None,
    container_name: str = None,
):
    raise NotImplementedError


def change_json(new_text: str, sln: int, sch: int, eln: int = None, ech: int = None):
    raise NotImplementedError
