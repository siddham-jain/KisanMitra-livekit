import httpx
from typing import AsyncIterator, Optional, List, Dict
from app.core.config import settings


class CerebrasClient:
    def __init__(self, api_key: Optional[str] = None, base_url: Optional[str] = None) -> None:
        self._api_key = api_key or settings.cerebras_api_key
        self._base_url = (base_url or settings.cerebras_api_base).rstrip("/")
        self._headers = {
            "Authorization": f"Bearer {self._api_key}" if self._api_key else "",
            "Content-Type": "application/json",
        }

    async def chat(self, messages: List[Dict], model: Optional[str] = None) -> Dict:
        url = f"{self._base_url}/chat/completions"
        payload = {"model": model or settings.cerebras_model, "messages": messages}
        async with httpx.AsyncClient(timeout=60) as client:
            resp = await client.post(url, json=payload, headers=self._headers)
            resp.raise_for_status()
            return resp.json()

    async def chat_stream(self, messages: List[Dict], model: Optional[str] = None) -> AsyncIterator[str]:
        url = f"{self._base_url}/chat/completions"
        payload = {"model": model or settings.cerebras_model, "messages": messages, "stream": True}
        async with httpx.AsyncClient(timeout=None) as client:
            async with client.stream("POST", url, json=payload, headers=self._headers) as resp:
                resp.raise_for_status()
                async for line in resp.aiter_lines():
                    if not line:
                        continue
                    yield line


cerebras_client = CerebrasClient()
