"""
Module init for the example agent.

This file configures a small, local logging filter so noisy
third-party info logs (e.g. watchfiles) don't flood the console
when running `langgraph dev`.

If you want to change verbosity, update the logger names or
the level below.
"""
import logging

# Raise the log level for noisy components so only warnings+ show.
for _name in ("watchfiles", "langgraph_runtime_inmem.queue"):
	logging.getLogger(_name).setLevel(logging.WARNING)

