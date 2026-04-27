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
        raise NotImplementedError

    def update_fqsn(self, enc_scope=None):
        pass

    def resolve_link(self, obj_tree):
        pass

    def require_link(self):
        raise NotImplementedError

    def get_type(self, no_link=False):
        raise NotImplementedError

    def get_desc(self, no_link=False):
        raise NotImplementedError

    def get_type_obj(self, obj_tree):
        raise NotImplementedError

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
        raise NotImplementedError

    def is_optional(self):
        pass

    def is_callable(self):
        pass

    def is_parameter(self):
        raise NotImplementedError

    def set_parameter_val(self, val: str):
        raise NotImplementedError

    def set_external_attr(self):
        raise NotImplementedError

    def check_definition(self, obj_tree, known_types=None, interface=False):
        pass

    def _check_definition_type_def(
        self, obj_tree, desc_obj_name, known_types, type_match
    ):
        pass
