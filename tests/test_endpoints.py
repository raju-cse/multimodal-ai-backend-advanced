import pytest
from fastapi.testclient import TestClient
from app.main import app
client = TestClient(app)

def test_root():
    r = client.get('/')
    assert r.status_code == 200

def test_register_and_login():
    r = client.post('/api/auth/register', json={'email':'test@example.com','password':'pass123'})
    assert r.status_code == 200
    r = client.post('/api/auth/login', json={'email':'test@example.com','password':'pass123'})
    assert r.status_code == 200
    token = r.json().get('access_token')
    assert token
