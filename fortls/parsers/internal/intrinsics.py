from __future__ import annotations

import glob
import json
import os
from pathlib import Path

from fortls.helper_functions import fortran_md, get_placeholders, map_keywords

from .ast import FortranAST
from .base import FortranObj
from .function import Function
from .module import Module
from .subroutine import Subroutine
from .type import Type
from .use import Use
from .variable import Variable

try:
    intrinsic_ast = FortranAST()
except NotImplementedError:
    intrinsic_ast = None
lowercase_intrinsics = False


def set_lowercase_intrinsics():
    raise NotImplementedError


def intrinsics_case(name: str, args: str):
    raise NotImplementedError


class Intrinsic(FortranObj):
    def __init__(
        self,
        name: str,
        type: int,
        doc_str: str | None = None,
        args: str = "",
        parent=None,
    ):
        raise NotImplementedError

    def get_type(self):
        raise NotImplementedError

    def get_desc(self):
        raise NotImplementedError

    def get_snippet(self, name_replace=None, drop_arg=-1):
        pass

    def get_signature(self):
        pass

    def get_hover(self, long=False):
        pass

    def get_hover_md(self, long=False):
        pass

    def is_callable(self):
        pass


def load_intrinsics():
    raise NotImplementedError


def get_intrinsic_keywords(statements, keywords, context=-1):
    raise NotImplementedError


def update_m_intrinsics():
    pass
