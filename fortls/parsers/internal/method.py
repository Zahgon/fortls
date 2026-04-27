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
        super().__init__(
            file_ast,
            line_number,
            name,
            var_desc,
            keywords,
            keyword_info,
            kind=proc_ptr,
            link_obj=link_obj,
        )
        self.drop_arg: int = -1
        self.pass_name: str = keyword_info.get("pass")
        if link_obj is None:
            self.link_name = get_paren_substring(self.get_desc(True).lower())

    def set_parent(self, parent_obj):
        self.parent = parent_obj
        if self.parent.get_type() == CLASS_TYPE_ID:
            if self.keywords.count(KEYWORD_ID_DICT["nopass"]) == 0:
                self.drop_arg = 0
            if (
                (self.parent.contains_start is not None)
                and (self.sline > self.parent.contains_start)
                and (self.link_name is None)
            ):
                self.link_name = self.name.lower()

    def get_snippet(self, name_replace=None, drop_arg=-1):
        pass

    def get_type(self, no_link=False):
        if (not no_link) and (self.link_obj is not None):
            return self.link_obj.get_type()
        # Generic
        return METH_TYPE_ID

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
