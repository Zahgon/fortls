from __future__ import annotations

import contextlib
from typing import TYPE_CHECKING

from fortls.constants import MODULE_TYPE_ID

from .imports import Import, ImportTypes
from .use import Use

if TYPE_CHECKING:
    from .scope import Scope


def get_use_tree(
    scope: Scope,
    use_dict: dict[str, Use | Import],
    obj_tree: dict,
    only_list: list[str] = None,
    rename_map: dict[str, str] = None,
    curr_path: list[str] = None,
):
    raise NotImplementedError


def find_in_scope(
    scope: Scope,
    var_name: str,
    obj_tree: dict,
    interface: bool = False,
    local_only: bool = False,
    var_line_number: int = None,
):
    raise NotImplementedError


def find_in_workspace(
    obj_tree: dict, query: str, filter_public: bool = False, exact_match: bool = False
):
    raise NotImplementedError


def climb_type_tree(var_stack, curr_scope: Scope, obj_tree: dict):
    """Walk up user-defined type sequence to determine final field type"""
    raise NotImplementedError
