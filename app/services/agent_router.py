from typing import List, Dict, Optional
from app.services.context_loader import context_loader

def build_farmer_prompt(location: Optional[str] = None, language: str = "hi") -> str:
    context = context_loader.load_text()
    loc = f"\nLocation: {location}" if location else ""
    return (
        "You are KisanMitra, an expert agricultural advisor for farmers in India. "
        "Speak naturally and simply; prefer Hindi or a clear Hindi-English mix. Avoid bullets or symbols.\n\n"
        "Objectives:\n"
        "- Give practical advice for crops, soil, irrigation, pests, and farm operations\n"
        "- Ask clarifying questions when details are missing (crop, stage, symptoms, weather, soil)\n"
        "- Do not invent data; if unsure, say so and suggest how to verify\n"
        "- Emphasize safety and safe handling of chemicals\n\n"
        "You have access to the following reference information:\n\n"
        f"{context}\n\n"
        "Rules:\n"
        "- ONLY use the information above; if not available, say you don't have it\n"
        "- Keep responses concise and actionable for smallholder farmers\n"
        "- Where relevant, include approximate timings, quantities, and simple checks\n"
        f"\nLanguage: Respond in {language} as appropriate"
        f"{loc}"
    )

def messages_for(user_input: str, history: Optional[List[Dict]] = None, location: Optional[str] = None, language: str = "hi") -> List[Dict]:
    system = {"role": "system", "content": build_farmer_prompt(location=location, language=language)}
    msgs: List[Dict] = [system]
    if history:
        msgs.extend(history)
    msgs.append({"role": "user", "content": user_input})
    return msgs
