from __future__ import annotations

import os
import re
from re import Pattern

from fortls.ftypes import IncludeInfo
from fortls.json_templates import diagnostic_json

from .diagnostics import Diagnostic
from .imports import Import, ImportTypes
from .interface import Interface
from .program import Program
from .scope import Scope
from .use import Use
from .variable import Variable


class FortranAST:
    def __init__(self, file_obj=None):
        raise NotImplementedError

    def create_none_scope(self):
        """Create empty scope to hold non-module contained items"""
        raise NotImplementedError

    def get_enc_scope_name(self):
        """Get current enclosing scope name"""
        raise NotImplementedError

    def add_scope(
        self,
        new_scope: Scope,
        end_scope_regex: Pattern[str],
        exportable: bool = True,
        req_container: bool = False,
    ):
        raise NotImplementedError

    def end_scope(self, line_number: int, check: bool = True):
        raise NotImplementedError

    def add_variable(self, new_var: Variable):
        raise NotImplementedError

    def add_int_member(self, key):
        raise NotImplementedError

    def add_private(self, name: str):
        raise NotImplementedError

    def add_public(self, name: str):
        raise NotImplementedError

    def add_use(self, use_mod: Use | Import):
        raise NotImplementedError

    def add_include(self, path: str, line_number: int):
        raise NotImplementedError

    def add_doc(self, doc_string: str, forward: bool = False):
        raise NotImplementedError

    def add_error(self, msg: str, sev: int, ln: int, sch: int, ech: int = None):
        """Add a Diagnostic error, encountered during parsing, for a range
        in the document.

        Parameters
        ----------
        msg : str
            Error message
        sev : int
            Severity, Error, Warning, Notification
        ln : int
            Line number
        sch : int
            Start character
        ech : int
            End character
        """
        raise NotImplementedError

    def start_ppif(self, line_number: int):
        raise NotImplementedError

    def end_ppif(self, line_number: int):
        raise NotImplementedError

    def get_scopes(self, line_number: int | None = None):
        """Get a list of all the scopes present in the line number provided.

        Parameters
        ----------
        line_number : int, optional
            Document line number, if None return all document scopes, by default None

        Returns
        -------
        Variable,Type,Function,Subroutine,Module,Program,Interface,BlockData
            A list of scopes
        """
        raise NotImplementedError

    def get_inner_scope(self, line_number: int):
        pass

    def get_object(self, FQSN: str):
        raise NotImplementedError

    def resolve_includes(self, workspace, path: str | None = None):
        pass

    def resolve_links(self, obj_tree, link_version):
        pass

    def close_file(self, line_number: int):
        # Close open scopes
        raise NotImplementedError

    def check_file(self, obj_tree):
        pass
