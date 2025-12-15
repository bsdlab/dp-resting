import pyglet
import pytest

from resting_task.context import load_context
from resting_task.utils.logging import logger
from resting_task.utils.marker import get_marker_writer

logger.setLevel("DEBUG")


def load_context_test(**kwargs):
    # deactivate connection to serial for these tests
    kw = {"write_to_serial": False, "write_to_logger": True, "write_to_lsl": False}
    mw = get_marker_writer(**kw)
    ctx = load_context(marker_writer=mw, **kwargs)
    return ctx


def test_ctx_loading():
    ctx = load_context_test()
    assert ctx.resting_duration_s == 300.0  # default is 5 minutes


def test_ctx_stimuli_creation():
    kw = {"write_to_serial": False, "write_to_logger": True, "write_to_lsl": False}
    mw = get_marker_writer(**kw)

    ctx = load_context(marker_writer=mw)
    ctx.add_window(pyglet.window.Window(fullscreen=False, height=800, width=1200))

    ctx.create_stimuli()

    assert "fixation" in ctx.known_stimuli
    assert "instruction" in ctx.known_stimuli
    assert ctx.known_stimuli["fixation"] is not None
    assert ctx.known_stimuli["instruction"] is not None


def test_ctx_window_attachment():
    ctx = load_context_test()
    assert not ctx.has_window_attached
    
    ctx.add_window(pyglet.window.Window(fullscreen=False, height=800, width=1200))
    assert ctx.has_window_attached
    assert ctx.window is not None
