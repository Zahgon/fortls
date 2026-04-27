from __future__ import annotations

from typing import TYPE_CHECKING

from fortls.constants import FUNCTION_TYPE_ID
from fortls.helper_functions import get_keywords

from .subroutine import Subroutine

if TYPE_CHECKING:
    from .ast import FortranAST
    from .variable import Variable


class Function(Subroutine):
    def __init__(
        self,
        file_ast: FortranAST,
        line_number: int,
        name: str,
        args: str = "",
        mod_flag: bool = False,
        keywords: list = None,
        keyword_info: dict = None,
        result_type: str = None,
        result_name: str = None,
    ):
        super().__init__(file_ast, line_number, name, args, mod_flag, keywords)
        self.args: str = args.replace(" ", "").lower()
        self.args_snip: str = self.args
        self.arg_objs: list = []
        self.in_children: list = []
        self.missing_args: list = []
        self.mod_scope: bool = mod_flag
        self.result_name: str = result_name
        self.result_type: str = result_type
        self.result_obj: Variable = None
        self.keyword_info: dict = keyword_info
        # Set the implicit result() name to be the function name
        if self.result_name is None:
            self.result_name = self.name
        # Used in Associated blocks
        if self.keyword_info is None:
            self.keyword_info = {}

    def copy_interface(self, copy_source: Function):
        # Call the parent class method
        pass

    def resolve_link(self, obj_tree):
        pass

    def get_type(self, no_link=False):
        return FUNCTION_TYPE_ID

    def get_desc(self):
        token = "FUNCTION"
        return f"{self.result_type} {token}" if self.result_type else token

    def is_callable(self):
        pass

    def get_hover(self, long: bool = False, drop_arg: int = -1) -> tuple[str, str]:
        """Construct the hover message for a FUNCTION.
        Two forms are produced here the `long` i.e. the normal for hover requests

        [MODIFIERS] FUNCTION NAME([ARGS]) RESULT(RESULT_VAR)
          TYPE, [ARG_MODIFIERS] :: [ARGS]
          TYPE, [RESULT_MODIFIERS] :: RESULT_VAR

        note: intrinsic functions will display slightly different,
        `RESULT_VAR` and its `TYPE` might not always be present

        short form, used when functions are arguments in functions and subroutines:

        FUNCTION NAME([ARGS]) :: ARG_LIST_NAME

        Parameters
        ----------
        long : bool, optional
            toggle between long and short hover results, by default False
        drop_arg : int, optional
            Ignore argument at position `drop_arg` in the argument list, by default -1

        Returns
        -------
        tuple[str, bool]
            String representative of the hover message and the `long` flag used
        """
        pass

    # TODO: fix this
    def get_interface(self, name_replace=None, drop_arg=-1, change_strings=None):
        pass
