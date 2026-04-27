from __future__ import annotations

from typing import TYPE_CHECKING

from fortls.constants import CLASS_TYPE_ID, KEYWORD_ID_DICT, VAR_TYPE_ID, FRegex
from fortls.helper_functions import fortran_md, get_keywords, get_paren_substring

from .base import FortranObj
from .diagnostics import Diagnostic
from .utilities import find_in_scope, find_in_workspace

if TYPE_CHECKING:
    from .ast import FortranAST
    from .imports import Import
    from .use import Use


class Variable(FortranObj):
    def __init__(
        self,
        file_ast: FortranAST,
        line_number: int,
        name: str,
        var_desc: str,
        keywords: list,
        keyword_info: dict = None,
        kind: str | None = None,
        link_obj=None,
    ):
        super().__init__()
        if keyword_info is None:
            keyword_info = {}
        self.file_ast: FortranAST = file_ast
        self.sline: int = line_number
        self.eline: int = line_number
        self.name: str = name
        self.desc: str = var_desc
        self.keywords: list = keywords
        self.keyword_info: dict = keyword_info
        self.kind: str | None = kind
        self.children: list = []
        self.use: list[Use | Import] = []
        self.link_obj = None
        self.type_obj = None
        self.is_const: bool = False
        self.is_external: bool = False
        self.param_val: str = None
        self.link_name: str = None
        self.callable: bool = FRegex.CLASS_VAR.match(self.get_desc(True)) is not None
        self.FQSN: str = self.name.lower()
        if link_obj is not None:
            self.link_name = link_obj.lower()
        if file_ast.enc_scope_name is not None:
            self.FQSN = f"{file_ast.enc_scope_name.lower()}::{self.name.lower()}"
        if self.keywords.count(KEYWORD_ID_DICT["public"]) > 0:
            self.vis = 1
        if self.keywords.count(KEYWORD_ID_DICT["private"]) > 0:
            self.vis = -1
        if self.keywords.count(KEYWORD_ID_DICT["parameter"]) > 0:
            self.is_const = True
        if (
            self.keywords.count(KEYWORD_ID_DICT["external"]) > 0
            or self.desc.lower() == "external"
        ):
            self.is_external = True

    def update_fqsn(self, enc_scope=None):
        pass

    def resolve_link(self, obj_tree):
        pass

    def require_link(self):
        return self.link_name is not None

    def get_type(self, no_link=False):
        if (not no_link) and (self.link_obj is not None):
            return self.link_obj.get_type()
        # Normal variable
        return VAR_TYPE_ID

    def get_desc(self, no_link=False):
        if not no_link and self.link_obj is not None:
            return self.link_obj.get_desc()
        # Normal variable
        return self.desc + self.kind if self.kind else self.desc

    def get_type_obj(self, obj_tree):
        if self.link_obj is not None:
            return self.link_obj.get_type_obj(obj_tree)
        if (self.type_obj is None) and (self.parent is not None):
            type_name = get_paren_substring(self.get_desc(no_link=True))
            if type_name is not None:
                search_scope = self.parent
                if search_scope.get_type() == CLASS_TYPE_ID:
                    search_scope = search_scope.parent
                if search_scope is not None:
                    type_name = type_name.strip().lower()
                    type_obj = find_in_scope(search_scope, type_name, obj_tree)
                    if type_obj is not None:
                        self.type_obj = type_obj
        return self.type_obj

    # XXX: unused delete or use for associate blocks
    def set_dim(self, dim_str):
        pass

    def get_snippet(self, name_replace=None, drop_arg=-1):
        pass

    def get_hover(self, long=False, drop_arg=-1) -> tuple[str, str]:
        pass

    def get_hover_md(self, long=False, drop_arg=-1):
        pass

    def get_keywords(self):
        # TODO: if local keywords are set they should take precedence over link_obj
        # Alternatively, I could do a dictionary merge with local variables
        # having precedence by default and use a flag to override?
        if self.link_obj is not None:
            return get_keywords(self.link_obj.keywords, self.link_obj.keyword_info)
        return get_keywords(self.keywords, self.keyword_info)

    def is_optional(self):
        pass

    def is_callable(self):
        pass

    def is_parameter(self):
        return self.is_const

    def set_parameter_val(self, val: str):
        self.param_val = val

    def set_external_attr(self):
        self.keywords.append(KEYWORD_ID_DICT["external"])
        self.is_external = True

    def check_definition(self, obj_tree, known_types=None, interface=False):
        pass

    def _check_definition_type_def(
        self, obj_tree, desc_obj_name, known_types, type_match
    ):
        pass
