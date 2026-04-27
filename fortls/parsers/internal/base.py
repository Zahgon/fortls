from __future__ import annotations

from fortls.constants import BASE_TYPE_ID
from fortls.helper_functions import fortran_md


# Fortran object classes
class FortranObj:
    def __init__(self):
        raise NotImplementedError

    def set_default_vis(self, new_vis: int):
        raise NotImplementedError

    def set_visibility(self, new_vis: int):
        raise NotImplementedError

    def set_parent(self, parent_obj):
        raise NotImplementedError

    def add_doc(self, doc_str: str):
        raise NotImplementedError

    def update_fqsn(self, enc_scope=None):
        pass

    def end(self, line_number: int):
        raise NotImplementedError

    def resolve_inherit(self, obj_tree, inherit_version):
        pass

    def require_inherit(self):
        return False

    def resolve_link(self, obj_tree):
        pass

    def require_link(self):
        return False

    def get_type(self, no_link=False):
        raise NotImplementedError

    def get_type_obj(self, obj_tree):
        return None

    def get_desc(self):
        return "unknown"

    def get_snippet(self, name_replace=None, drop_arg=-1):
        pass

    def get_documentation(self):
        pass

    def get_hover(self, long=False, drop_arg=-1) -> tuple[str | None, str | None]:
        pass

    def get_hover_md(self, long=False, drop_arg=-1) -> str:
        pass

    def get_signature(self, drop_arg=-1):
        pass

    def get_interface(self, name_replace=None, drop_arg=-1, change_strings=None):
        pass

    def get_children(self, public_only=False):
        raise NotImplementedError

    def get_ancestors(self):
        raise NotImplementedError

    def get_diagnostics(self):
        pass

    def get_implicit(self):
        pass

    def get_actions(self, sline, eline):
        pass

    def is_optional(self):
        pass

    def is_mod_scope(self):
        pass

    def is_callable(self):
        pass

    def is_external_int(self):
        pass

    def is_abstract(self):
        pass

    def req_named_end(self):
        return False

    def check_valid_parent(self):
        pass

    def check_definition(self, obj_tree, known_types: dict = None, interface=False):
        pass
