from livekit.agents import AgentSession, JobContext, WorkerOptions
from app.agents.farmer_agent import create_farmer_agent


async def entrypoint(ctx: JobContext):
    await ctx.connect()

    # Start a session with the Farmer (KisanMitra) agent; transfers/tools can be added later
    session = AgentSession()
    await session.start(room=ctx.room, agent=create_farmer_agent())


# Usage: run as a separate process or integrate into a process manager
# from livekit import agents as _agents
# _agents.cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint))

worker_options = WorkerOptions(entrypoint_fnc=entrypoint)
