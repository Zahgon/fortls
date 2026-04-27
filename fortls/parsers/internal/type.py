from __future__ import annotations

import copy
from typing import TYPE_CHECKING

from fortls.constants import BLOCK_TYPE_ID, CLASS_TYPE_ID, KEYWORD_ID_DICT
from fortls.json_templates import range_json
from fortls.jsonrpc import path_to_uri

from .diagnostics import Diagnostic
from .scope import Scope
from .utilities import find_in_scope

if TYPE_CHECKING:
    from .ast import FortranAST


class Type(Scope):
    def __init__(
        self,
        file_ast: FortranAST,
        line_number: int,
        name: str,
        keywords: list,
    ):
        super().__init__(file_ast, line_number, name, keywords)
        self.in_children: list = []
        self.inherit = None
        self.inherit_var = None
        self.inherit_tmp = None
        self.inherit_version = -1
        self.abstract = self.keywords.count(KEYWORD_ID_DICT["abstract"]) > 0
        if self.keywords.count(KEYWORD_ID_DICT["public"]) > 0:
            self.vis = 1
        if self.keywords.count(KEYWORD_ID_DICT["private"]) > 0:
            self.vis = -1

    def get_type(self, no_link=False):
        return CLASS_TYPE_ID

    def get_desc(self):
        return "TYPE"

    def get_children(self, public_only=False):
        tmp_list = copy.copy(self.children)
        tmp_list.extend(self.in_children)
        return tmp_list

    def resolve_inherit(self, obj_tree, inherit_version):
        pass

    def _resolve_inherit_parent(self, obj_tree, inherit_version):
        # Resolve parent inheritance while avoiding circular recursion
        pass

    def require_inherit(self):
        return True

    def get_overridden(self, field_name):
        pass

    def check_valid_parent(self):
        pass

    def get_diagnostics(self):
        pass

    def get_actions(self, sline, eline):
        pass

    def get_hover(self, long=False, drop_arg=-1) -> tuple[str, str]:
        pass
