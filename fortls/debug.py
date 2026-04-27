from __future__ import annotations

import logging
import os
import pprint
import sys

import json5

from .helper_functions import only_dirs, resolve_globs
from .jsonrpc import JSONRPC2Connection, ReadWriter, path_from_uri
from .langserver import LangServer
from .parsers.internal.parser import FortranFile, preprocess_file


class DebugError(Exception):
    """Base class for debug CLI."""


class ParameterError(DebugError):
    """Exception raised for errors in the parameters."""


def is_debug_mode(args):
    debug_flags = [
        "debug_diagnostics",
        "debug_symbols",
        "debug_completion",
        "debug_signature",
        "debug_definition",
        "debug_hover",
        "debug_implementation",
        "debug_references",
        "debug_rename",
        "debug_actions",
        "debug_rootpath",
        "debug_workspace_symbols",
    ]
    return any(getattr(args, flag, False) for flag in debug_flags)


def debug_lsp(args, settings):
    debug_functions = {
        "debug_rootpath": debug_rootpath,
        "debug_diagnostics": debug_diagnostics,
        "debug_symbols": debug_symbols,
        "debug_workspace_symbols": debug_workspace_symbols,
        "debug_completion": debug_completion,
        "debug_hover": debug_hover,
        "debug_signature": debug_signature,
        "debug_definition": debug_definition,
        "debug_references": debug_references,
        "debug_implementation": debug_implementation,
        "debug_rename": debug_rename,
        "debug_actions": debug_actions,
    }

    r, w = os.pipe()
    with os.fdopen(r, "rb") as buffer_in, os.fdopen(w, "wb") as buffer_out:
        server = LangServer(
            conn=JSONRPC2Connection(ReadWriter(buffer_in, buffer_out)),
            settings=settings,
        )
        for flag, function in debug_functions.items():
            if getattr(args, flag, False):
                function(args, server)
                separator()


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

    print("\nTesting parser")
    separator()

    ensure_file_accessible(args.debug_filepath)
    pp_suffixes, pp_defs, include_dirs = read_config(args.debug_rootpath, args.config)

    print(f'  File = "{args.debug_filepath}"')
    file_obj = FortranFile(args.debug_filepath, pp_suffixes)
    err_str, _ = file_obj.load_from_disk()
    if err_str:
        raise DebugError(f"Reading file failed: {err_str}")
    print(f"  Detected format: {'fixed' if file_obj.fixed else 'free'}")
    print("\n" + "=" * 80 + "\nParser Output\n" + "=" * 80 + "\n")
    file_ast = file_obj.parse(debug=True, pp_defs=pp_defs, include_dirs=include_dirs)
    print("\n" + "=" * 80 + "\nObject Tree\n" + "=" * 80 + "\n")
    for obj in file_ast.get_scopes():
        print(f"{obj.get_type()}: {obj.FQSN}")
        print_children(obj)
    print("\n" + "=" * 80 + "\nExportable Objects\n" + "=" * 80 + "\n")
    for _, obj in file_ast.global_dict.items():
        print(f"{obj.get_type()}: {obj.FQSN}")
    separator()


def debug_preprocessor(args):
    """Debug the preprocessor of the Language Server
    Triggered by `--debug_preprocessor` option.

    Parameters
    ----------
    args : Namespace
        The arguments parsed from the `ArgumentParser`
    """

    def sep_lvl2(heading: str):
        print("\n" + "=" * 75 + f"\n{heading}\n" + "=" * 75)

    print("\nTesting preprocessor")
    separator()

    logging.basicConfig(level=logging.DEBUG, stream=sys.stdout, format="%(message)s")

    file = args.debug_filepath
    ensure_file_accessible(file)
    with open(file, encoding="utf-8") as f:
        lines = f.readlines()

    root = args.debug_rootpath if args.debug_rootpath else os.path.dirname(file)
    _, pp_defs, include_dirs = read_config(root, args.config)

    sep_lvl2("Preprocessor Pass:")
    output, skips, defines, defs = preprocess_file(
        lines, file, pp_defs, include_dirs, debug=True
    )

    sep_lvl2("Preprocessor Skipped Lines:")
    for line in skips:
        print(f"  {line}")

    sep_lvl2("Preprocessor Macros:")
    for key, value in defs.items():
        print(f"  {key} = {value}")

    sep_lvl2("Preprocessor Defines (#define):")
    for line in defines:
        print(f"  {line}")

    sep_lvl2("Preprocessor Final Output:")
    for line in output:
        print(rf"  {line.rstrip()}")

    separator()


def ensure_file_accessible(filepath: str):
    """Ensure the file exists and is accessible, raising an error if not."""
    if not os.path.isfile(filepath):
        raise DebugError(f"File '{filepath}' does not exist or is not accessible")
    print(f'  File = "{filepath}"')


def check_request_params(args, loc_needed=True):
    pass


def locate_config(root: str, input_config: str) -> str | None:
    default_conf_files = [input_config, ".fortlsrc", ".fortls.json5", ".fortls"]
    present_conf_files = [
        os.path.isfile(os.path.join(root, f)) for f in default_conf_files
    ]
    if not any(present_conf_files):
        return None

    # Load the first config file found
    for f, present in zip(default_conf_files, present_conf_files):
        if not present:
            continue
        config_path = os.path.join(root, f)
        return config_path


def read_config(root: str | None, input_config: str):
    pp_suffixes = None
    pp_defs = {}
    include_dirs = set()
    if root is None:
        return pp_suffixes, pp_defs, include_dirs

    # Check for config files
    config_path = locate_config(root, input_config)
    print(f"  Config file = {config_path}")
    if config_path is None or not os.path.isfile(config_path):
        return pp_suffixes, pp_defs, include_dirs

    try:
        with open(config_path, encoding="utf-8") as fhandle:
            config_dict = json5.load(fhandle)
            pp_suffixes = config_dict.get("pp_suffixes", None)
            pp_defs = config_dict.get("pp_defs", {})
            for path in config_dict.get("include_dirs", set()):
                include_dirs.update(only_dirs(resolve_globs(path, root)))

            if isinstance(pp_defs, list):
                pp_defs = {key: "" for key in pp_defs}
    except ValueError as e:
        print(f"Error {e} while parsing '{config_path}' settings file")

    return pp_suffixes, pp_defs, include_dirs


def debug_generic(args, test_label, lsp_request, format_results, loc_needed=True):
    pass


def print_results(results, format_results, args):
    """Helper function to print results based on detail level requested."""
    pass


def print_children(obj, indent=""):
    for child in obj.get_children():
        print(f"  {indent}{child.get_type()}: {child.FQSN}")
        print_children(child, indent + "  ")


def separator():
    print("=" * 80)
