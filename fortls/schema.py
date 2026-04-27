from __future__ import annotations

import json
import pathlib

from pydantic import Field, create_model

from fortls.interface import cli


def create_schema(root: pathlib.Path | None = None):
    raise NotImplementedError


if __name__ == "__main__":
    create_schema()
