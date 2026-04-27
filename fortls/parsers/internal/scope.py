from __future__ import annotations

import copy
from typing import TYPE_CHECKING
from typing import Type as T

from fortls.constants import (
    BLOCK_TYPE_ID,
    FUNCTION_TYPE_ID,
    INTERFACE_TYPE_ID,
    MODULE_TYPE_ID,
    SUBMODULE_TYPE_ID,
    SUBROUTINE_TYPE_ID,
)
from fortls.json_templates import range_json

from .base import FortranObj
from .diagnostics import Diagnostic
from .imports import Import
from .utilities import find_in_scope

if TYPE_CHECKING:
    from .ast import FortranAST
    from .use import Use


class Scope(FortranObj):
    def __init__(
        self,
        file_ast: FortranAST,
        line_number: int,
        name: str,
        keywords: list = None,
    ):
        raise NotImplementedError

    def copy_from(self, copy_source: Scope):
        # Pass the reference, we don't want shallow copy since that would still
        # result into 2 versions of attributes between copy_source and self
        pass

    def add_use(self, use_mod: Use | Import):
        raise NotImplementedError

    def set_inherit(self, inherit_type):
        raise NotImplementedError

    def set_parent(self, parent_obj):
        raise NotImplementedError

    def set_implicit(self, implicit_flag, line_number):
        raise NotImplementedError

    def mark_contains(self, line_number):
        raise NotImplementedError

    def add_child(self, child):
        raise NotImplementedError

    def update_fqsn(self, enc_scope=None):
        pass

    def add_member(self, member):
        raise NotImplementedError

    def get_children(self, public_only=False) -> list[T[FortranObj]]:
        raise NotImplementedError

    def check_definitions(self, obj_tree) -> list[Diagnostic]:
        """Check for definition errors in scope"""
        pass

    def check_use(self, obj_tree):
        pass

    def add_subroutine(self, interface_string, no_contains=False):
        pass
