from __future__ import annotations


# Helper classes
class Use:
    """AST node for USE statement"""

    def __init__(
        self,
        mod_name: str,
        only_list: set[str] = None,
        rename_map: dict[str, str] = None,
        line_number: int = 0,
    ):
        raise NotImplementedError

    @property
    def line_number(self):
        pass

    @line_number.setter
    def line_number(self, line_number: int):
        pass

    def rename(self, only_list: list[str] = None):
        """Rename ONLY:, statements"""
        pass
