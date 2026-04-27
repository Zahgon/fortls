from __future__ import annotations

from typing import TYPE_CHECKING
from typing import Type as T

from fortls.constants import (
    BASE_TYPE_ID,
    FUNCTION_TYPE_ID,
    INTERFACE_TYPE_ID,
    SUBMODULE_TYPE_ID,
    SUBROUTINE_TYPE_ID,
)

from .function import Function
from .module import Module
from .subroutine import Subroutine

if TYPE_CHECKING:
    from .ast import FortranAST
    from .interface import Interface
    from .scope import Scope


class Submodule(Module):
    def __init__(
        self,
        file_ast: FortranAST,
        line_number: int,
        name: str,
        ancestor_name: str = "",
    ):
        raise NotImplementedError

    def get_type(self, no_link=False):
        raise NotImplementedError

    def get_desc(self):
        return "SUBMODULE"

    def get_ancestors(self):
        raise NotImplementedError

    def resolve_inherit(self, obj_tree, inherit_version):
        pass

    def require_inherit(self):
        return True

    def resolve_link(self, obj_tree):
        pass

    def require_link(self):
        return True
