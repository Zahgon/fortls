from __future__ import annotations

from typing import TYPE_CHECKING

from fortls.constants import CLASS_TYPE_ID, KEYWORD_ID_DICT, METH_TYPE_ID
from fortls.helper_functions import get_paren_substring

from .utilities import find_in_scope
from .variable import Variable

if TYPE_CHECKING:
    from .ast import FortranAST


class Method(Variable):  # i.e. TypeBound procedure
    def __init__(
        self,
        file_ast: FortranAST,
        line_number: int,
        name: str,
        var_desc: str,
        keywords: list,
        keyword_info: dict,
        proc_ptr: str = "",  # procedure pointer e.g. `foo` in `procedure(foo)`
        link_obj=None,
    ):
        raise NotImplementedError

    def set_parent(self, parent_obj):
        raise NotImplementedError

    def get_snippet(self, name_replace=None, drop_arg=-1):
        pass

    def get_type(self, no_link=False):
        raise NotImplementedError

    def get_documentation(self):
        pass

    def get_hover(self, long=False, drop_arg=-1) -> tuple[str, str]:
        pass

    def get_signature(self, drop_arg=-1):
        pass

    def get_interface(self, name_replace=None, drop_arg=-1, change_strings=None):
        pass

    def resolve_link(self, obj_tree):
        pass

    def is_callable(self):
        pass

    def check_definition(self, obj_tree, known_types=None, interface=False):
        pass
