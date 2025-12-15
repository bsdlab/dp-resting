# Dareplane Resting State Paradigm

A simple resting state paradigm implementation that displays a fixation cross for a specified duration. This is useful for baseline recordings in neuroscience experiments.

## Installation

The paradigm has been tested with `python 3.12` but should also run under older python versions as it is relatively lightweight on requirements.
You can check your python version with `python --version` from the terminal.

Start by cloning this repository:

```bash
git clone git@github.com:bsdlab/dp-resting.git
cd dp-resting
```

#### Virtual environment

Optionally, create a virtual environment

```bash
python -m venv resting_venv
```

then activate with

```bash
# for Unix
source ./resting_venv/bin/activate

# for powershell on Windows
.\resting_venv\Scripts\activate.ps1

# for cmd on Windows
.\resting_venv\Scripts\activate.bat
```

#### Requirements

Install requirements with pip

```bash
pip install -U pip
pip install -r requirements.txt
```

## Running the paradigm

To run the resting state paradigm with default settings (5 minutes):

```bash
python -m resting_task.main
```

To specify a custom duration (in seconds):

```bash
python -m resting_task.main --duration_s=180  # for 3 minutes
```

For a list of available CLI parameters, you can use:

```bash
python -m resting_task.main --help
```

### Available Parameters

- `duration_s` (float, default: 300.0): Duration of the resting state in seconds
- `logger_level` (str, default: None): Logging level (DEBUG, INFO, WARNING, ERROR)
- `write_to_serial` (bool, default: False): Whether to write markers to serial port
- `show_fps` (bool, default: False): Whether to show frames per second on screen

## Configuration

The configurations can be found under `./configs` and are sorted as follows:

- `gui.yaml`: Parameters regarding the `pyglet` window, such as size, font_size, fullscreen etc.
  - Note: If the configured screensize does not match your screen, the text might appear off center, depending on your pyglet version. Make adjustments or run it in `fullscreen: False` mode.
- `logging.yaml`: Parameters for the used logger, also including the log file
- `marker_writer.yaml`: Parameters for how markers should be sent and written, concerning e.g. the LSL stream or markers sent to serial port.
- `task.yaml`: Parameters concerning the actual task, such as duration and marker values

## Starting the Dareplane server

To start the server standalone (not from within a [`control_room`](https://github.com/bsdlab/dp-control-room)), use:

```bash
python -m api.server
```

Then you should be able to connect via `telnet` on `127.0.0.1 8080` for testing purposes.
