from dataclasses import dataclass, field
from pathlib import Path

import pyglet
import yaml

from resting_task.utils.logging import logger
from resting_task.utils.marker import MarkerWriter, get_marker_writer


@dataclass
class RestingContext:
    """
    A class to represent the context for the Resting paradigm.

    Attributes
    ----------
    startblock_mrk : int
        Marker for the start of a block. See configs/task.yaml.
    endblock_mrk : int
        Marker for the end of a block. See configs/task.yaml.
    resting_duration_s : float
        Duration in seconds for the resting state. See configs/task.yaml.
    instruction_time_s : float
        Duration in seconds for instruction display. See configs/task.yaml.
    font_size : int
        Font size for stimuli. See configs/gui.yaml.
    instruction_font_size : int
        Font size for instructions. See configs/gui.yaml.
    fullscreen : bool
        Flag for fullscreen mode. See configs/gui.yaml.
    screen_width : int
        Width of the screen. See configs/gui.yaml.
    screen_height : int
        Height of the screen. See configs/gui.yaml.
    marker_writer : MarkerWriter
        Marker writer for the resting paradigm.
    has_window_attached : bool
        Flag indicating if a window is attached.
    """

    startblock_mrk: int = 0
    endblock_mrk: int = 0
    resting_duration_s: float = 300.0
    instruction_time_s: float = 1000.0
    font_size: int = 36
    instruction_font_size: int = 16
    fullscreen: bool = False
    screen_width: int = 1920
    screen_height: int = 1080
    marker_writer: MarkerWriter = field(default_factory=get_marker_writer)
    has_window_attached: bool = False
    window: pyglet.window.Window | None = None
    current_stimuli: list = field(default_factory=list)
    known_stimuli: dict = field(default_factory=dict)

    def add_window(self, window: pyglet.window.Window):
        self.window = window
        self.has_window_attached = True
        logger.info("Window attached to context")

    def create_stimuli(self):
        """Create the fixation cross and instruction text"""
        assert self.has_window_attached, "Need to add window first"

        fixation_cross = pyglet.text.Label(
            "+",
            font_name="Arial",
            font_size=self.font_size,
            x=self.window.width // 2,
            y=self.window.height // 2,
            anchor_x="center",
            anchor_y="center",
            color=(255, 255, 255, 255),
        )

        instruction_text = (
            "Resting State\n\n"
            "Please relax and focus on the fixation cross.\n"
            "Try to minimize movement and keep your eyes open.\n\n"
            "Press SPACE to begin."
        )

        instruction = pyglet.text.Label(
            instruction_text,
            font_name="Arial",
            font_size=self.instruction_font_size,
            x=self.window.width // 2,
            y=self.window.height // 2,
            anchor_x="center",
            anchor_y="center",
            color=(255, 255, 255, 255),
            multiline=True,
            width=800,
            align="center",
        )

        self.known_stimuli["fixation"] = fixation_cross
        self.known_stimuli["instruction"] = instruction
        logger.info("Stimuli created")

    def close_context(self):
        """Clean up resources"""
        if self.window:
            self.window.close()
        logger.info("Context closed")


def load_context(
    marker_writer: MarkerWriter | None = None,
) -> RestingContext:
    """
    Load the context for the Resting paradigm.

    Parameters
    ----------
    marker_writer : MarkerWriter | None, optional
        The marker writer to use. If None, a default marker writer is created.

    Returns
    -------
    RestingContext
        The loaded context for the Resting paradigm.
    """

    task_cfg_path = Path("./configs/task.yaml")
    task_cfg = yaml.safe_load(open(task_cfg_path))

    gui_cfg_path = Path("./configs/gui.yaml")
    gui_cfg = yaml.safe_load(open(gui_cfg_path))

    if marker_writer is None:
        marker_writer = get_marker_writer()

    ctx = RestingContext(
        startblock_mrk=task_cfg["markers"]["startblock_mrk"],
        endblock_mrk=task_cfg["markers"]["endblock_mrk"],
        resting_duration_s=task_cfg["general"]["resting_duration_s"],
        instruction_time_s=task_cfg["general"]["instruction_time_s"],
        font_size=gui_cfg["font_size"],
        instruction_font_size=gui_cfg["instruction_font_size"],
        fullscreen=gui_cfg["fullscreen"],
        screen_width=gui_cfg["screen_width"],
        screen_height=gui_cfg["screen_height"],
        marker_writer=marker_writer,
    )

    logger.info("Resting context loaded")
    return ctx
