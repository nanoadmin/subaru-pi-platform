#!/usr/bin/env python3
"""Collie Motorplex long circuit GPS simulator compatibility entrypoint."""

import os

from gps_track_sim import main


DEFAULT_TRACK_FILE = os.path.join(os.path.dirname(__file__), "collie_motorplex_long_loop.json")


if __name__ == "__main__":
    raise SystemExit(main(default_track_file=DEFAULT_TRACK_FILE, default_sim_track="collie-long"))
