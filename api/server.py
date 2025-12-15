from functools import partial

from dareplane_utils.default_server.server import DefaultServer
from fire import Fire

from resting_task.run_subprocess import run_block_subprocess
from resting_task.utils.logging import logger


def main(port: int = 8080, ip: str = "127.0.0.1", loglevel: int = 30):
    logger.setLevel(loglevel)

    pcommand_map = {
        "RUN RESTING": run_block_subprocess,
    }

    logger.debug("Pcommands setup")

    server = DefaultServer(
        port,
        ip=ip,
        pcommand_map=pcommand_map,
        name="resting_paradigm",
        logger=logger,
    )

    server.init_server()
    server.start_listening()

    return 0


if __name__ == "__main__":
    Fire(main)
