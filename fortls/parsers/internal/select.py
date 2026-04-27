from __future__ import annotations

from typing import TYPE_CHECKING

from fortls.constants import SELECT_TYPE_ID

from .block import Block
from .variable import Variable

if TYPE_CHECKING:
    from .ast import FortranAST


class Select(Block):
    def __init__(
        self,
        file_ast: FortranAST,
        line_number: int,
        name: str,
        select_info,
    ):
        raise NotImplementedError

    def get_type(self, no_link=False):
        raise NotImplementedError

    def get_desc(self):
        return "SELECT"

    def is_type_binding(self):
        raise NotImplementedError

    def is_type_region(self):
        raise NotImplementedError

    def create_binding_variable(self, file_ast, line_number, var_desc, case_type):
        raise NotImplementedError
