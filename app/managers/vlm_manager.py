from transformers import Blip2Processor, Blip2ForConditionalGeneration
import torch
from app.config import settings
from typing import Dict

class VLMManager:
    def __init__(self, model_id: str | None = None, device: str | None = None):
        self.model_id = model_id or settings.VLM_MODEL_ID
        self.device = device or ('cuda' if torch.cuda.is_available() else 'cpu')
        self._load_model()

    def _load_model(self):
        print(f'Loading VLM model {self.model_id} on {self.device} ...')
        self.processor = Blip2Processor.from_pretrained(self.model_id)
        self.model = Blip2ForConditionalGeneration.from_pretrained(self.model_id).to(self.device)

    def process_image(self, image_path: str) -> Dict:
        from PIL import Image
        image = Image.open(image_path).convert('RGB')
        inputs = self.processor(images=image, return_tensors='pt').to(self.device)
        generated_ids = self.model.generate(**inputs, max_new_tokens=64)
        caption = self.processor.batch_decode(generated_ids, skip_special_tokens=True)[0]
        return {
            "model": self.model_id,
            "image_path": image_path,
            "caption": caption,
            "embeddings": None
        }
