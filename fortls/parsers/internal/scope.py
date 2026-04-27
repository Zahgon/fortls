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
        super().__init__()
        if keywords is None:
            keywords = []
        self.file_ast: FortranAST = file_ast
        self.sline: int = line_number
        self.eline: int = line_number
        self.name: str = name
        self.children: list[T[Scope]] = []
        self.members: list = []
        self.use: list[Use | Import] = []
        self.keywords: list = keywords
        self.inherit = None
        self.parent = None
        self.contains_start = None
        self.implicit_line = None
        self.FQSN: str = self.name.lower()
        if file_ast.enc_scope_name is not None:
            self.FQSN = f"{file_ast.enc_scope_name.lower()}::{self.name.lower()}"

    def copy_from(self, copy_source: Scope):
        # Pass the reference, we don't want shallow copy since that would still
        # result into 2 versions of attributes between copy_source and self
        pass

    def add_use(self, use_mod: Use | Import):
        self.use.append(use_mod)

    def set_inherit(self, inherit_type):
        self.inherit = inherit_type

    def set_parent(self, parent_obj):
        self.parent = parent_obj

    def set_implicit(self, implicit_flag, line_number):
        self.implicit_vars = implicit_flag
        self.implicit_line = line_number

    def mark_contains(self, line_number):
        if self.contains_start is not None:
            raise ValueError
        self.contains_start = line_number

    def add_child(self, child):
        self.children.append(child)
        child.set_parent(self)

    def update_fqsn(self, enc_scope=None):
        pass

    def add_member(self, member):
        self.members.append(member)

    def get_children(self, public_only=False) -> list[T[FortranObj]]:
        if not public_only:
            return copy.copy(self.children)
        pub_children = []
        for child in self.children:
            if (child.vis < 0) or ((self.def_vis < 0) and (child.vis <= 0)):
                continue
            if child.name.startswith("#GEN_INT"):
                pub_children.append(child)
                continue
            pub_children.append(child)
        return pub_children

    def check_definitions(self, obj_tree) -> list[Diagnostic]:
        """Check for definition errors in scope"""
        pass

    def check_use(self, obj_tree):
        pass

    def add_subroutine(self, interface_string, no_contains=False):
        pass
