import json
from app.managers.vlm_manager import VLMManager
from app.managers.llm_manager import LLMManager
from concurrent.futures import ThreadPoolExecutor
from typing import Optional
from datetime import datetime

_executor = ThreadPoolExecutor(max_workers=2)

class MultimodalManager:
    def __init__(self, vlm: VLMManager | None = None, llm: LLMManager | None = None):
        self.vlm = vlm or VLMManager()
        self.llm = llm or LLMManager()

    def _compose_prompt(self, text: Optional[str], image_info: Optional[dict]) -> str:
        parts = []
        parts.append("You are a helpful assistant that can reason about images and text together.")
        if image_info:
            parts.append(f"Image caption: {image_info.get('caption')}")
            if image_info.get('embeddings'):
                parts.append("An embedding vector is provided for the image.")
        if text:
            parts.append(f"User question: {text}")
        parts.append("Provide a clear, concise answer and reference the image content if needed.")
        prompt = "\n\n".join(parts)
        return prompt

    def handle_multimodal_chat(self, text: str | None, image_path: str | None) -> dict:
        image_info = None
        if image_path:
            image_info = self.vlm.process_image(image_path)
        prompt = self._compose_prompt(text, image_info)
        future = _executor.submit(self.llm.generate, prompt)
        response_text = future.result()
        return {
            "response_text": response_text,
            "llm_model": self.llm.model_id,
            "vlm_model": self.vlm.model_id,
            "image_info": image_info,
            "timestamp": datetime.utcnow().isoformat()
        }
