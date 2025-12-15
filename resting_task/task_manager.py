import time
from functools import partial

import pyglet

from resting_task.context import RestingContext
from resting_task.utils.logging import logger


class RestingStateManager:
    """
    A simple state manager for the Resting paradigm.
    Transitions from: instruction -> resting -> end
    """

    def __init__(self, ctx: RestingContext):
        self.ctx = ctx
        self.current_state = "instruction"
        self.start_time = None

    def start_block(self):
        """Start the resting block with instructions"""
        logger.debug("Showing instructions")
        self.ctx.marker_writer.write(self.ctx.startblock_mrk, lsl_marker="start_block")
        self.ctx.current_stimuli = [self.ctx.known_stimuli["instruction"]]
        
        self.ctx.window.push_handlers(
            on_key_press=partial(instruction_skip_handler, ctx=self.ctx, smgr=self)
        )

    def start_resting(self):
        """Start the resting state"""
        logger.info("Starting resting state")
        self.current_state = "resting"
        self.start_time = time.time()
        self.ctx.current_stimuli = [self.ctx.known_stimuli["fixation"]]
        
        pyglet.clock.schedule_once(
            lambda dt: self.end_block(), self.ctx.resting_duration_s
        )

    def end_block(self):
        """End the resting block"""
        logger.info("Ending resting state")
        self.ctx.marker_writer.write(self.ctx.endblock_mrk, lsl_marker="end_block")
        self.ctx.current_stimuli = []
        pyglet.app.exit()


def instruction_skip_handler(symbol, modifiers, ctx: RestingContext, smgr: RestingStateManager):
    """Handler to skip instructions with SPACE key"""
    if symbol == pyglet.window.key.SPACE and smgr.current_state == "instruction":
        logger.debug("Instructions skipped")
        smgr.start_resting()
    return pyglet.event.EVENT_HANDLED


def on_escape_exit_handler(symbol, modifiers, ctx: RestingContext):
    """Handler to exit on ESC key"""
    if symbol == pyglet.window.key.ESCAPE:
        logger.info("ESC pressed - exiting")
        pyglet.app.exit()
    return pyglet.event.EVENT_HANDLED


def on_draw(ctx: RestingContext, fps_display=None):
    """Drawing callback"""
    ctx.window.clear()
    for stimulus in ctx.current_stimuli:
        stimulus.draw()
    if fps_display:
        fps_display.draw()
