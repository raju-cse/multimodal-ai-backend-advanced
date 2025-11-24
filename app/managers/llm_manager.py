from transformers import AutoTokenizer, AutoModelForCausalLM, pipeline
import torch
from app.config import settings

class LLMManager:
    def __init__(self, model_id: str | None = None, device: str | None = None):
        self.model_id = model_id or settings.LLM_MODEL_ID
        self.device = device or ('cuda' if torch.cuda.is_available() else 'cpu')
        self._load_model()

    def _load_model(self):
        print(f'Loading LLM model {self.model_id} on {self.device} ...')
        self.tokenizer = AutoTokenizer.from_pretrained(self.model_id, use_fast=True)
        self.model = AutoModelForCausalLM.from_pretrained(self.model_id, torch_dtype=torch.float16 if self.device=='cuda' else None, device_map='auto' if self.device=='cuda' else None)
        self.generator = pipeline('text-generation', model=self.model, tokenizer=self.tokenizer, device=0 if self.device=='cuda' else -1)

    def generate(self, prompt: str, max_tokens: int = 256) -> str:
        outputs = self.generator(prompt, max_new_tokens=max_tokens, do_sample=False)
        return outputs[0]['generated_text']
