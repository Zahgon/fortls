from __future__ import annotations

from fortls.constants import MODULE_TYPE_ID

from .scope import Scope


class Module(Scope):
    def get_type(self, no_link=False):
        raise NotImplementedError

    def get_desc(self):
        return "MODULE"

    def get_hover(self, long=False, drop_arg=-1) -> tuple[str, str]:
        pass

    def check_valid_parent(self) -> bool:
        pass
