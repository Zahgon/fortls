from __future__ import annotations

from fortls.json_templates import diagnostic_json, location_json
from fortls.jsonrpc import path_to_uri


class Diagnostic:
    def __init__(
        self, sline: int, message: str, severity: int = 1, find_word: str = None
    ):
        raise NotImplementedError

    def add_related(self, path: str, line: int, message: str):
        pass

    def build(self, file_obj):
        pass
