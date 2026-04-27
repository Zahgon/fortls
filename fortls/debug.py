from __future__ import annotations

import logging
import os
import pprint
import sys

try:
    import json5
except ImportError:
    json5 = None

from .helper_functions import only_dirs, resolve_globs
from .jsonrpc import JSONRPC2Connection, ReadWriter, path_from_uri
from .langserver import LangServer
from .parsers.internal.parser import FortranFile, preprocess_file


class DebugError(Exception):
    """Base class for debug CLI."""


class ParameterError(DebugError):
    """Exception raised for errors in the parameters."""


def is_debug_mode(args):
    raise NotImplementedError


def debug_lsp(args, settings):
    raise NotImplementedError


def debug_rootpath(args, server):
    pass


def debug_diagnostics(args, server):
    pass


def debug_symbols(args, server):
    pass


def debug_workspace_symbols(args, server):
    pass


def debug_completion(args, server):
    pass


def debug_hover(args, server):
    pass


def debug_signature(args, server):
    pass


def debug_definition(args, server):
    pass


def debug_references(args, server):
    pass


def debug_implementation(args, server):
    pass


def debug_rename(args, server):
    pass


def debug_actions(args, server):
    pass


def process_file_changes(file_path, changes, file_contents):
    pass


def debug_parser(args):
    """Debug the parser of the Language Server
    Triggered by `--debug_parser` option.

    Parameters
    ----------
    args : Namespace
        The arguments parsed from the `ArgumentParser`
    """
    raise NotImplementedError


def debug_preprocessor(args):
    """Debug the preprocessor of the Language Server
    Triggered by `--debug_preprocessor` option.

    Parameters
    ----------
    args : Namespace
        The arguments parsed from the `ArgumentParser`
    """
    raise NotImplementedError


def ensure_file_accessible(filepath: str):
    """Ensure the file exists and is accessible, raising an error if not."""
    raise NotImplementedError


def check_request_params(args, loc_needed=True):
    pass


def locate_config(root: str, input_config: str) -> str | None:
    raise NotImplementedError


def read_config(root: str | None, input_config: str):
    raise NotImplementedError


def debug_generic(args, test_label, lsp_request, format_results, loc_needed=True):
    pass


def print_results(results, format_results, args):
    """Helper function to print results based on detail level requested."""
    pass


def print_children(obj, indent=""):
    raise NotImplementedError


def separator():
    raise NotImplementedError
