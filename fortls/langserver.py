from __future__ import annotations

import json
import logging
import os
import re
import subprocess
import sys
import traceback
import urllib.request
from multiprocessing import Pool
from pathlib import Path
from typing import Pattern
from urllib.error import URLError

try:
    import json5
except ImportError:
    json5 = None
from packaging import version

# Local modules
from fortls.constants import (
    CLASS_TYPE_ID,
    FORTRAN_LITERAL,
    FUNCTION_TYPE_ID,
    INTERFACE_TYPE_ID,
    METH_TYPE_ID,
    MODULE_TYPE_ID,
    SELECT_TYPE_ID,
    SUBROUTINE_TYPE_ID,
    VAR_TYPE_ID,
    FRegex,
    Severity,
    log,
)
from fortls.helper_functions import (
    expand_name,
    fortran_md,
    get_line_prefix,
    get_paren_level,
    get_var_stack,
    only_dirs,
    resolve_globs,
    set_keyword_ordering,
)
from fortls.json_templates import change_json, symbol_json, uri_json
from fortls.jsonrpc import JSONRPC2Connection, path_from_uri, path_to_uri
from fortls.parsers.internal.ast import FortranAST
from fortls.parsers.internal.imports import Import
from fortls.parsers.internal.intrinsics import (
    Intrinsic,
    get_intrinsic_keywords,
    load_intrinsics,
    set_lowercase_intrinsics,
)
from fortls.parsers.internal.parser import FortranFile, get_line_context
from fortls.parsers.internal.scope import Scope
from fortls.parsers.internal.use import Use
from fortls.parsers.internal.utilities import (
    climb_type_tree,
    find_in_scope,
    find_in_workspace,
    get_use_tree,
)
from fortls.parsers.internal.variable import Variable
from fortls.regex_patterns import create_src_file_exts_str
from fortls.version import __version__

# Global regexes
# TODO: I think this can be replaced by fortls.regex_patterns type & class
TYPE_DEF_REGEX = re.compile(r"[ ]*(TYPE|CLASS)[ ]*\([a-z0-9_ ]*$", re.I)


class LangServer:
    def __init__(self, conn, settings: dict):
        raise NotImplementedError

    def post_message(self, msg: str, severity: int = Severity.error, exc_info=False):
        raise NotImplementedError

    def run(self):
        # Run server
        raise NotImplementedError

    def handle(self, request: dict):
        raise NotImplementedError

    def serve_initialize(self, request: dict):
        # Setup language server
        pass

    def serve_workspace_symbol(self, request):
        pass

    def serve_document_symbols(self, request: dict):
        pass

    def serve_autocomplete(self, request: dict):
        #
        pass

    def get_definition(
        self,
        def_file: FortranFile,
        def_line: int,
        def_char: int,
        hover_req: bool = False,
    ):
        """Return the Fortran object for the definition that matches the
        Fortran file, line number, column number

        Parameters
        ----------
        def_file : fortran_file
            File to query
        def_line : int
            Line position in the file
        def_char : int
            Column position in the file
        hover_req : bool, optional
            Flag to enable if calling from a hover request, by default False

        Returns
        -------
        fortran_var | fortran_include | None
            Fortran object
        """
        pass

    def serve_signature(self, request: dict):
        pass

    def get_all_references(
        self,
        def_obj,
        type_mem: bool,
        file_obj: FortranFile = None,
    ):
        # Search through all files
        pass

    def serve_references(self, request):
        # Get parameters from request
        pass

    def serve_definition(self, request: dict):
        # Get parameters from request
        pass

    def serve_hover(self, request: dict):
        pass

    def serve_implementation(self, request: dict):
        # Get parameters from request
        pass

    def serve_rename(self, request: dict):
        # Get parameters from request
        pass

    def serve_codeActions(self, request: dict):
        pass

    def send_diagnostics(self, uri: str):
        pass

    def get_diagnostics(self, uri: str):
        pass

    def serve_onChange(self, request: dict):
        # Update workspace from file sent by editor
        pass

    def serve_onOpen(self, request: dict):
        pass

    def serve_onClose(self, request: dict):
        pass

    def serve_onSave(
        self, request: dict, did_open: bool = False, did_close: bool = False
    ):
        # Update workspace from file on disk
        pass

    def update_workspace_file(
        self,
        filepath: str,
        read_file: bool = False,
        allow_empty: bool = False,
        update_links: bool = False,
    ):
        # Update workspace from file contents and path
        pass

    @staticmethod
    def file_init(
        filepath: str,
        pp_defs: dict,
        pp_suffixes: list[str],
        include_dirs: set[str],
        sort: bool,
    ):
        """Initialise a Fortran file

        Parameters
        ----------
        filepath : str
            Path to file
        pp_defs : dict
            Preprocessor definitions
        pp_suffixes : list[str]
            Preprocessor file extension, additional to default
        include_dirs : set[str]
            Preprocessor only include directories, not used by normal parser
        sort : bool
            Whether or not keywords should be sorted

        Returns
        -------
        fortran_file | str
            A Fortran file object or a string containing the error message
        """
        pass

    def workspace_init(self):
        """Initialise the workspace root across multiple threads"""
        pass

    def serve_exit(self, request: dict) -> None:
        # Exit server
        pass

    def serve_default(self, request: dict):
        """Raise an error in the Language Server

        Parameters
        ----------
        request : dict
            client dictionary with requests

        Raises
        ------
        JSONRPC2Error
            error with code -32601
        """
        raise NotImplementedError

    def _load_config_file(self) -> None:
        """Loads the configuration file for the Language Server"""
        pass

    def _load_config_file_dirs(self, config_dict: dict) -> None:
        pass

    def _load_config_file_general(self, config_dict: dict) -> None:
        # General options ------------------------------------------------------
        pass

    def _load_config_file_preproc(self, config_dict: dict) -> None:
        pass

    def _resolve_globs_in_paths(self) -> None:
        """Resolves glob patterns in `excl_paths`, `source_dirs` and `include_dirs`.
        Also performs the exclusion of `excl_paths` from `source_dirs`.
        """
        pass

    def _add_source_dirs(self) -> None:
        """Will recursively add all subdirectories that contain Fortran
        source files only if the option `source_dirs` has not been specified
        in the configuration file or no configuration file is present
        """
        pass

    def _get_source_files(self) -> list[str]:
        """Get all the source files present in `self.source_dirs`,
        exclude any files found in `self.excl_paths`^ and ignore
        any files ending with `self.excl_suffixes`.

        ^: the only case where this has not allready happened is when
           `source_dirs` is not specified or a configuration file is not present

        Returns
        -------
        list[str]
            List of source Fortran source files
        """
        pass

    def _config_logger(self, request) -> None:
        """Configures the logger to save Language Server requests/responses to a file
        the logger will by default output to the main (stderr, stdout) channels.
        """
        pass

    def _load_intrinsics(self) -> None:
        # Load intrinsics
        pass

    def _create_ref_link(self, obj) -> dict:
        """Create a link reference to an object"""
        pass

    def _update_version_pypi(self, test: bool = False):
        """Fetch updates from PyPi for fortls

        Parameters
        ----------
        test : bool, optional
            flag used to override exit checks, only for unittesting, by default False
        """
        pass


def update_recursion_limit(limit: int) -> None:
    """Update the recursion limit of the Python interpreter

    Parameters
    ----------
    limit : int
        New recursion limit

    Examples
    --------
    >>> update_recursion_limit(10000)
    """
    pass


class JSONRPC2Error(Exception):
    def __init__(self, code, message, data=None):
        raise NotImplementedError
