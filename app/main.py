import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import auth, chat, users
from app.config import settings

app = FastAPI(title="Multimodal AI Backend - Advanced")

app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_methods=['*'],
    allow_headers=['*'],
)

app.include_router(auth.router, prefix='/api/auth', tags=['auth'])
app.include_router(users.router, prefix='/api/users', tags=['users'])
app.include_router(chat.router, prefix='/api/chat', tags=['chat'])

@app.on_event("startup")
async def startup_event():
    from app.db_init import init_db
    init_db()
    print("Startup complete")

@app.get('/')
def root():
    return {"status":"ok","service":"multimodal-ai-backend-advanced"}
