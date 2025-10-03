#!/usr/bin/env python3
"""
Console test for the sales agent - no LiveKit room needed.
Uses your local mic/speakers directly.
"""

from livekit.agents import cli, WorkerOptions
from app.agents.worker import entrypoint

if __name__ == "__main__":
    # Use the console command to test locally
    cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint))
