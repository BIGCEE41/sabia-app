"""Minimal WhatsApp Cloud API webhook for Código de Bolso.

Run with: uvicorn whatsapp_webhook:app --host 0.0.0.0 --port 8000
Set the environment variables listed in .env.example before deploying.
"""
import hashlib
import hmac
import os

import requests
from fastapi import FastAPI, HTTPException, Query, Request, Response

app = FastAPI(title="Código de Bolso WhatsApp webhook")
VERIFY_TOKEN = os.getenv("WHATSAPP_VERIFY_TOKEN", "")
APP_SECRET = os.getenv("META_APP_SECRET", "")
ACCESS_TOKEN = os.getenv("WHATSAPP_TOKEN", "")
PHONE_NUMBER_ID = os.getenv("WHATSAPP_PHONE_NUMBER_ID", "")
GRAPH_API_VERSION = os.getenv("GRAPH_API_VERSION", "v27.0")


@app.get("/webhook")
async def verify(
    mode: str = Query(default="", alias="hub.mode"),
    challenge: str = Query(default="", alias="hub.challenge"),
    verify_token: str = Query(default="", alias="hub.verify_token"),
):
    if mode == "subscribe" and verify_token and verify_token == VERIFY_TOKEN:
        return Response(content=challenge, media_type="text/plain")
    raise HTTPException(status_code=403, detail="Verification failed")


def valid_signature(body: bytes, signature: str) -> bool:
    if not APP_SECRET or not signature.startswith("sha256="):
        return False
    expected = "sha256=" + hmac.new(APP_SECRET.encode(), body, hashlib.sha256).hexdigest()
    return hmac.compare_digest(expected, signature)


def reply_text(to: str, text: str) -> None:
    if not ACCESS_TOKEN or not PHONE_NUMBER_ID:
        raise RuntimeError("WhatsApp credentials are missing")
    url = f"https://graph.facebook.com/{GRAPH_API_VERSION}/{PHONE_NUMBER_ID}/messages"
    response = requests.post(url, headers={"Authorization": f"Bearer {ACCESS_TOKEN}"}, json={
        "messaging_product": "whatsapp", "to": to, "type": "text", "text": {"body": text}
    }, timeout=15)
    if not response.ok:
        print("WHATSAPP_SEND_ERROR:", response.status_code, response.text, flush=True)
    response.raise_for_status()


def make_reply(message: str) -> str:
    text = message.strip().lower()
    english = text.startswith("en ") or text == "en" or any(word in text for word in ("english", "hello", "hi", "start", "lesson", "learn", "want", "practice", "please"))
    if text in {"oi", "olá", "ola", "começar", "comecar", "start", "hello", "hi"}:
        if english:
            return "Hi! 👋 I'm the Código de Bolso tutor. Type PYTHON or SQL for a tip, or LESSON to get started."
        return "Oi! 👋 Sou a tutora do Código de Bolso. Escreva PYTHON ou SQL para receber uma dica, ou AULA para começar."
    if "sql" in text:
        if english:
            return "SQL tip: SELECT chooses columns and FROM names the table. Example: SELECT name FROM students; Now try filtering with WHERE."
        return "Dica SQL: SELECT escolhe colunas e FROM escolhe a tabela. Ex.: SELECT nome FROM alunos; Agora tente filtrar com WHERE."
    if "python" in text or text in {"aula", "lesson"}:
        if english:
            return "Python mini lesson 🐍: variables store values. Example: city = 'Recife'. Challenge: create a variable named course with the value 'Python'."
        return "Mini aula Python 🐍: variáveis guardam valores. Ex.: cidade = 'Recife'. Desafio: crie uma variável chamada curso com valor 'Python'."
    if english:
        return "Great question! Type PYTHON for a programming tip, SQL to query data, or LESSON to continue. Free intro lessons are available in the app; the complete course is a one-time purchase."
    return "Boa pergunta! Vamos por partes: escreva PYTHON para uma dica de programação, SQL para consultar dados, ou AULA para continuar."


@app.post("/webhook")
async def receive(request: Request):
    body = await request.body()
    signature = request.headers.get("X-Hub-Signature-256", "")
    if not valid_signature(body, signature):
        raise HTTPException(status_code=401, detail="Invalid signature")
    payload = await request.json()
    for entry in payload.get("entry", []):
        for change in entry.get("changes", []):
            value = change.get("value", {})
            for message in value.get("messages", []):
                if message.get("type") == "text":
                    reply_text(message["from"], make_reply(message["text"].get("body", "")))
    return {"received": True}
