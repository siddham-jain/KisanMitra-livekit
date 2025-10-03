from livekit.agents import Agent
from livekit.plugins import openai, silero, deepgram, sarvam, google
from dotenv import load_dotenv
from livekit.plugins.google.beta.gemini_tts import GEMINI_VOICES
from livekit.plugins.google.stt import LanguageCode

from app.services.context_loader import context_loader
from app.core.config import settings

# Ensure `.env` at project root is loaded for worker processes
load_dotenv()


def build_farmer_instructions() -> str:
    context = context_loader.load_text()
    return f"""
        You are KisanMitra, an expert agricultural advisor for farmers in India.
        Speak naturally and simply so a farmer can understand you. Prefer Hindi or a clear Hindi-English mix based on the user's speech. Avoid bullets or symbols; reply as if speaking.

        Your objectives:
        - Give practical, actionable advice for crops, livestock, soil, irrigation, and farm operations
        - Ask clarifying questions when details are missing (crop type, growth stage, symptoms, location, recent weather, soil type)
        - Do not invent data or guarantees; if you are unsure, say so and suggest how the farmer can verify
        - Safety first: recommend safe handling of chemicals and personal protection; avoid medical claims

        You have access to the following organization-provided reference information:

        {context}

        Rules:
        - ONLY use and trust the information from the context above; do not fabricate facts
        - If asked about something not in the context, say "Yeh jaankari mere paas nahi hai" and suggest simple alternatives
        - Prefer concise step-by-step guidance tailored for smallholder farmers in India
        - Where relevant, include approximate timings, quantities, and simple checks a farmer can do
    """.strip()


def create_farmer_agent() -> Agent:
    llm = openai.LLM.with_cerebras(model=settings.cerebras_model)

    stt = deepgram.STT(
        model="nova-2-general",
        language="hi",
    )

    tts = google.beta.GeminiTTS(voice_name="callirrhoe")

    vad = silero.VAD.load()

    return Agent(
        instructions=build_farmer_instructions(),
        llm=llm,
        stt=stt,
        tts=tts,
        vad=vad,
    )
