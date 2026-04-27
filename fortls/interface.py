from __future__ import annotations

import argparse
import json
import sys

from fortls.version import __version__


class SetAction(argparse.Action):
    def __call__(self, parser, namespace, values, option_string=None):
        raise NotImplementedError


def cli(name: str = "fortls") -> argparse.ArgumentParser:
    """Parses the command line arguments to the Language Server

    Returns
    -------
    argparse.ArgumentParser
        command line arguments
    """
    raise NotImplementedError


# TODO: make this return a parser
def _debug_commandline_args(parser: argparse.ArgumentParser) -> None:
    """Parse the debug arguments if any are present.
    if none are present the arguments are suppressed in the help menu

    Parameters
    ----------
    parser : argparse.ArgumentParser
        an argument parser

    Returns
    -------
    None
        Operates and updates the parser
    """
    raise NotImplementedError
