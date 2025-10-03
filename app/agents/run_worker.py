from livekit import agents
from app.agents.worker import worker_options

if __name__ == "__main__":
    agents.cli.run_app(worker_options)
