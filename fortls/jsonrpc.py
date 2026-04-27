import json
import os
import queue
import threading
from collections import deque
from pathlib import Path
from urllib.parse import quote, unquote

from fortls.constants import log


def path_from_uri(uri: str) -> str:
    # Convert file uri to path (strip html like head part)
    raise NotImplementedError


def path_to_uri(path: str) -> str:
    # Convert path to file uri (add html like head part)
    raise NotImplementedError


class JSONRPC2ProtocolError(Exception):
    pass


class ReadWriter:
    def __init__(self, reader, writer):
        raise NotImplementedError

    def readline(self, *args):
        raise NotImplementedError

    def read(self, *args):
        raise NotImplementedError

    def write(self, out):
        raise NotImplementedError


class TCPReadWriter(ReadWriter):
    def readline(self, *args):
        raise NotImplementedError

    def read(self, *args):
        raise NotImplementedError

    def write(self, out):
        raise NotImplementedError


class JSONRPC2Connection:
    def __init__(self, conn=None):
        raise NotImplementedError

    def _read_header_content_length(self, line):
        raise NotImplementedError

    def _receive(self):
        raise NotImplementedError

    def read_message(self, want=None):
        """Read a JSON RPC message sent over the current connection. If
        id is None, the next available message is returned."""
        raise NotImplementedError

    def _send(self, body):
        raise NotImplementedError

    def write_response(self, rid, result):
        raise NotImplementedError

    def write_error(self, rid, code, message, data=None):
        raise NotImplementedError

    def send_request(self, method, params):
        pass

    def send_notification(self, method, params):
        raise NotImplementedError

    def send_request_batch(self, requests):
        """Pipelines requests and returns responses.

        The responses is a generator where the nth response corresponds
        with the nth request. Users must read the generator until the end,
        otherwise you will leak a thread."""
        pass


def deque_find_and_pop(d, f):
    raise NotImplementedError


def write_rpc_request(rid, method, params):
    raise NotImplementedError


def write_rpc_notification(method, params):
    raise NotImplementedError


def read_rpc_messages(content):
    raise NotImplementedError
