from subprocess import Popen

from fire import Fire

from resting_task.main import run_paradigm_cli
from resting_task.utils.logging import logger


def run_paradigm(**kwargs):
    """
    Wrapping around the `resting_task.main.run_paradigm_cli`.
    Starting the Resting paradigm standalone in a pyglet window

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
    run_paradigm_cli(**kwargs)


def run_block_subprocess(**kwargs):
    kwargs_str = " ".join([f"--{k} {v}" for k, v in kwargs.items()])
    cmd = "python -m resting_task.run_subprocess " + kwargs_str
    logger.info(f"Starting subprocess with command: {cmd}")
    pid = Popen(cmd, shell=True)

    return pid


if __name__ == "__main__":
    Fire(run_paradigm)
