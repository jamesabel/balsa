"""End-to-end log delivery tests and helper written with OpenAI Codex."""

import sys
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from unittest.mock import Mock, call

import pytest

from balsa import Balsa, __author__, get_logger, guihandler


def _emit(tmp_path, monkeypatch, *, gui, verbose):
    name = "test_log_delivery"
    monkeypatch.setattr("balsa.balsa._g_balsa", None)
    log = get_logger(name)
    monkeypatch.setattr(log, "handlers", [])
    old_level, old_propagate = log.level, log.propagate
    balsa = Balsa(
        name,
        __author__,
        is_root=False,
        propagate=False,
        gui=gui,
        verbose=verbose,
        log_directory=tmp_path,
        log_formatter_string="%(levelname)s %(message)s",
        log_console_prefix="console: ",
        rate_limits={},
    )
    stdout, stderr = StringIO(), StringIO()
    # GUI initialization replaces both streams, so restore them even if a check fails.
    with redirect_stdout(stdout), redirect_stderr(stderr):
        try:
            balsa.init_logger()
            startup = balsa.log_path.read_text()
            log.debug("details")
            log.info("ready")
            log.warning("retry %d", 2)
            log.error("failed %s", "job")
            log.critical("stopped")
            print("from stdout")
            print("from stderr", file=sys.stderr)
        finally:
            balsa.remove()
            for handler in balsa.handlers.values():
                handler.close()
            log.setLevel(old_level)
            log.propagate = old_propagate

    lines = balsa.log_path.read_text().removeprefix(startup).splitlines()
    return lines, stdout.getvalue(), stderr.getvalue()


# AI-GENERATED TEST (OpenAI Codex) - delete this line to make this test human-owned.
@pytest.mark.parametrize("verbose", [False, True])
def test_file_and_console_delivery(tmp_path, monkeypatch, verbose):
    lines, stdout, stderr = _emit(tmp_path, monkeypatch, gui=False, verbose=verbose)
    records = ["INFO ready", "WARNING retry 2", "ERROR failed job", "CRITICAL stopped"]
    assert lines == (["DEBUG details"] if verbose else []) + records
    # StreamHandler defaults to stderr, leaving stdout available for application output.
    assert stdout == "from stdout\n"
    console_records = records if verbose else records[1:]
    assert stderr.splitlines() == [f"console: {record}" for record in console_records] + ["from stderr"]


# AI-GENERATED TEST (OpenAI Codex) - delete this line to make this test human-owned.
@pytest.mark.parametrize("verbose", [False, True])
def test_file_and_dialog_delivery(tmp_path, monkeypatch, verbose):
    # Only replace the Tk boundary. Balsa still selects the dialog, title and message.
    root = object()
    dialogs = Mock()
    monkeypatch.setattr(guihandler, "tkinter_present", True)
    monkeypatch.setattr(guihandler, "init_tkinter", lambda: root)
    monkeypatch.setattr(guihandler, "messagebox", dialogs, raising=False)

    lines, stdout, stderr = _emit(tmp_path, monkeypatch, gui=True, verbose=verbose)
    assert stdout == stderr == ""
    level = "WARNING" if verbose else "INFO"
    records = ["INFO ready", "WARNING retry 2", "ERROR failed job", "CRITICAL stopped", f"{level} from stdout", f"{level} from stderr"]
    assert lines == (["DEBUG details"] if verbose else []) + records

    errors = [
        call.showerror("test_log_delivery : ERROR", "failed job", parent=root),
        call.showerror("test_log_delivery : CRITICAL", "stopped", parent=root),
    ]
    if verbose:
        assert dialogs.method_calls == [
            call.showwarning("test_log_delivery : WARNING", "retry 2", parent=root),
            *errors,
            call.showwarning("test_log_delivery : WARNING", "from stdout", parent=root),
            call.showwarning("test_log_delivery : WARNING", "from stderr", parent=root),
        ]
    else:
        assert dialogs.method_calls == errors
