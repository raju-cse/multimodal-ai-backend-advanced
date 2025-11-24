from fastapi import APIRouter, UploadFile, File, Form, Depends, BackgroundTasks, HTTPException
from pydantic import BaseModel
from typing import Optional
import shutil, os, json
from datetime import datetime
from app.managers.multimodal_manager import MultimodalManager
from app.db_init import SessionLocal
from app.models import ConversationLog, User
from app.api.users import get_current_user

router = APIRouter()
mm = MultimodalManager()

class ChatReq(BaseModel):
    text: Optional[str] = None

@router.post('/multimodal-chat')
async def multimodal_chat(background_tasks: BackgroundTasks, text: str = Form(None), image: UploadFile | None = File(None), user = Depends(get_current_user)):
    image_path = None
    if image:
        save_dir = "uploads"
        os.makedirs(save_dir, exist_ok=True)
        image_path = os.path.join(save_dir, image.filename)
        with open(image_path, "wb") as f:
            shutil.copyfileobj(image.file, f)

    try:
        result = mm.handle_multimodal_chat(text, image_path)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    def persist():
        db = SessionLocal()
        rec = ConversationLog(
            user_id = user.id if user else None,
            text_query = text,
            image_urls = json.dumps([image_path]) if image_path else None,
            response_text = result['response_text'],
            llm_model_name = result['llm_model'],
            vlm_model_name = result['vlm_model'],
            timestamp = datetime.utcnow()
        )
        db.add(rec)
        db.commit()
        db.close()

    background_tasks.add_task(persist)

    return {
        "response": result['response_text'],
        "meta": {
            "vlm": result['vlm_model'],
            "llm": result['llm_model'],
            "image_info": result['image_info']
        }
    }
