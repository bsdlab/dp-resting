from functools import partial
from pathlib import Path

import pyglet
import yaml
from fire import Fire

from resting_task.context import load_context
from resting_task.task_manager import (
    RestingStateManager,
    on_draw,
    on_escape_exit_handler,
)
from resting_task.utils.logging import add_file_handler, logger
from resting_task.utils.marker import get_marker_writer


def run_paradigm(
    duration_s: float = 300.0,
    logger_level: str | None = None,
    write_to_serial: bool = False,
    show_fps: bool = False,
):
    """
    Run the resting state paradigm.

    This function sets up and runs a resting state paradigm using the Pyglet library.
    It displays a fixation cross for a specified duration while optionally recording markers.

    Parameters
    ----------
    duration_s : float, optional
        The duration of the resting state in seconds. Default is 300.0 (5 minutes).
    logger_level : str | None, optional
        The logging level to set for the logger. If None, the level from the
        configuration file is used. Default is None.
    write_to_serial : bool, optional
        Whether to write markers to a serial port. Default is False.
    show_fps : bool, optional
        Whether to show the frames per second (FPS) on the screen. Default is False.

    Returns
    -------
    None
    """

    log_cfg = yaml.safe_load(open("./configs/logging.yaml"))
    log_path = Path(log_cfg["log_file"])
    log_path.parent.mkdir(exist_ok=True, parents=True)
    add_file_handler(log_path)
    logger.setLevel(log_cfg["level"])
    
    if logger_level is not None:
        logger.setLevel(logger_level)

    mw = get_marker_writer(write_to_serial=write_to_serial)
    ctx = load_context(marker_writer=mw)
    
    ctx.resting_duration_s = duration_s

    config = pyglet.gl.Config(double_buffer=True, depth_size=16)
    ctx.add_window(
        pyglet.window.Window(
            fullscreen=ctx.fullscreen,
            height=ctx.screen_height,
            width=ctx.screen_width,
            vsync=False,
            config=config,
        )
    )

    smgr = RestingStateManager(ctx=ctx)

    fps_display = (
        pyglet.window.FPSDisplay(window=ctx.window, color=(255, 255, 255, 255))
        if show_fps
        else None
    )

    ctx.window.push_handlers(
        on_draw=partial(on_draw, ctx=ctx, fps_display=fps_display),
        on_key_press=partial(on_escape_exit_handler, ctx=ctx),
    )

    ctx.create_stimuli()

    pyglet.clock.schedule_once(lambda dt: smgr.start_block(), 0.5)

    try:
        pyglet.app.run()
    finally:
        ctx.close_context()


def run_paradigm_cli(
    duration_s: float = 300.0,
    logger_level: str | None = None,
    write_to_serial: bool = False,
    show_fps: bool = False,
):
    """Starting the Resting paradigm standalone in a pyglet window

    Parameters
    ----------
    duration_s : float (default: 300.0)
        Duration of the resting state in seconds (default is 5 minutes)

    logger_level : str | None  (default: None)
        Configuration level for the logger. This will overwrite the value from `configs/logging.yaml`.
        Common python logging names are accepted: DEBUG, INFO, WARNING, ERROR

    write_to_serial : bool (default: False)
        If True, the marker writer will also consider the configuration for the serial output.
        Not used if no serial marker hardware is connected.

    show_fps: bool (default: False)
        If True, the FPS will be shown on the screen.
    """

    run_paradigm(
        duration_s=duration_s,
        logger_level=logger_level,
        write_to_serial=write_to_serial,
        show_fps=show_fps,
    )


if __name__ == "__main__":
    logger.handlers.pop()
    Fire(run_paradigm_cli)
