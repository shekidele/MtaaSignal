"""Optional narrative-only providers. Never use model output for numeric or risk decisions."""
import httpx
from core.config import settings
async def explain(prompt:str)->str:
    provider=settings.llm_provider.lower()
    if provider=="offline": return "Offline mode: deterministic local calculations are being used."
    async with httpx.AsyncClient(timeout=45) as client:
        if provider=="ollama":
            r=await client.post(f"{settings.ollama_base_url.rstrip('/')}/api/generate",json={"model":settings.ollama_model,"prompt":prompt,"stream":False})
            r.raise_for_status(); return r.json().get("response","")
        if provider=="openai":
            if not settings.openai_api_key: raise RuntimeError("OPENAI_API_KEY is required.")
            r=await client.post(f"{settings.openai_base_url.rstrip('/')}/chat/completions",headers={"Authorization":f"Bearer {settings.openai_api_key}"},json={"model":settings.openai_model,"messages":[{"role":"user","content":prompt}]})
            r.raise_for_status(); return r.json()["choices"][0]["message"]["content"]
    raise ValueError("LLM_PROVIDER must be offline, ollama, or openai.")
