"""Railway API for learning exercises, paid lessons, checkout, and WhatsApp."""
import os
import re
import sqlite3

import stripe
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from course_content import PAID_LESSONS
from python_sandbox import run_python

app = FastAPI(title="Código de Bolso payments")
stripe.api_key = os.getenv("STRIPE_SECRET_KEY", "")
APP_URL = os.getenv("APP_URL", "http://localhost:5500").rstrip("/")
COURSE_AMOUNT_CENTS = 8990
COURSE_CURRENCY = "brl"
CORS_ORIGINS = [origin.strip() for origin in os.getenv("CORS_ORIGINS", "http://localhost:5500,http://127.0.0.1:5500").split(",") if origin.strip()]

app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=False,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["Content-Type"],
)


class CheckoutRequest(BaseModel):
    email: str
    language: str = "pt"


class PythonRunRequest(BaseModel):
    code: str


class SqlRunRequest(BaseModel):
    query: str


@app.get("/health")
def health():
    return {"ready": bool(stripe.api_key), "course_price": "BRL 89.90", "payment_mode": "one_time"}


@app.post("/run-python")
def execute_python(body: PythonRunRequest):
    return {"output": run_python(body.code)}


@app.post("/run-sql")
def execute_sql(body: SqlRunRequest):
    if len(body.query) > 5000:
        raise HTTPException(status_code=400, detail="Query is too long")
    if not re.match(r"^\s*(SELECT|WITH)\b", body.query, flags=re.IGNORECASE):
        raise HTTPException(status_code=400, detail="The practice lab currently accepts read-only SELECT queries")
    con = sqlite3.connect(":memory:")
    con.row_factory = sqlite3.Row
    con.execute("CREATE TABLE students (id INTEGER, name TEXT, city TEXT, track TEXT)")
    con.executemany("INSERT INTO students VALUES (?,?,?,?)", [(1, "Ana", "Recife", "Python"), (2, "João", "Salvador", "SQL"), (3, "Lia", "Salvador", "Python"), (4, "Caio", "São Paulo", "SQL")])
    con.execute("CREATE TABLE enrollments (student_id INTEGER, course TEXT)")
    con.executemany("INSERT INTO enrollments VALUES (?,?)", [(1, "Python Basics"), (1, "SQL Basics"), (2, "SQL Basics"), (3, "Data Skills"), (4, "Python Basics")])
    allowed_actions = {sqlite3.SQLITE_SELECT, sqlite3.SQLITE_READ, sqlite3.SQLITE_FUNCTION, sqlite3.SQLITE_RECURSIVE}
    con.set_authorizer(lambda action, arg1, arg2, database, trigger: sqlite3.SQLITE_OK if action in allowed_actions and not (action == sqlite3.SQLITE_FUNCTION and (arg2 or "").lower() == "load_extension") else sqlite3.SQLITE_DENY)
    try:
        cursor = con.execute(body.query)
        if cursor.description:
            return {"columns": [column[0] for column in cursor.description], "rows": [list(row) for row in cursor.fetchmany(200)]}
        return {"message": f"Query executed. {cursor.rowcount} row(s) changed."}
    except sqlite3.Error as exc:
        raise HTTPException(status_code=400, detail=f"SQL error: {exc}") from exc
    finally:
        con.close()


@app.post("/checkout")
def create_checkout(body: CheckoutRequest):
    email = body.email.strip().lower()
    if not re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+", email):
        raise HTTPException(status_code=400, detail="Enter a valid email address")
    if not stripe.api_key:
        raise HTTPException(status_code=503, detail="Stripe is not configured")
    try:
        session_args = dict(
            mode="payment",
            line_items=[{
                "price_data": {
                    "currency": COURSE_CURRENCY,
                    "unit_amount": COURSE_AMOUNT_CENTS,
                    "product_data": {
                        "name": "Código de Bolso — Curso completo",
                        "description": "Acesso ao curso completo de Python e SQL, com pagamento único.",
                    },
                },
                "quantity": 1,
            }],
            customer_email=email,
            client_reference_id=email,
            success_url=f"{APP_URL}/?checkout_session_id={{CHECKOUT_SESSION_ID}}",
            cancel_url=APP_URL,
            metadata={"course": "codigo_de_bolso_full_course", "language": body.language},
        )
        if os.getenv("STRIPE_ENABLE_PIX", "false").lower() == "true":
            if COURSE_CURRENCY != "brl":
                raise HTTPException(status_code=400, detail="Pix requires a BRL course price")
            session_args["payment_method_types"] = ["card", "pix"]
        session = stripe.checkout.Session.create(**session_args)
        return {"url": session.url}
    except stripe.StripeError as exc:
        raise HTTPException(status_code=502, detail="Could not start Stripe Checkout") from exc


@app.get("/verify-session")
def verify_session(session_id: str):
    if not stripe.api_key:
        raise HTTPException(status_code=503, detail="Stripe is not configured")
    try:
        session = stripe.checkout.Session.retrieve(session_id, expand=["line_items"])
        paid = (
            session.mode == "payment"
            and session.payment_status == "paid"
            and session.metadata.get("course") == "codigo_de_bolso_full_course"
            and session.currency == COURSE_CURRENCY
            and session.amount_total == COURSE_AMOUNT_CENTS
        )
        return {"paid": bool(paid), "email": session.customer_details.email if paid and session.customer_details else None}
    except stripe.StripeError as exc:
        raise HTTPException(status_code=400, detail="Unable to verify this checkout session") from exc


@app.get("/course/lesson/{lesson_id}")
def get_paid_lesson(lesson_id: str, session_id: str):
    if lesson_id not in PAID_LESSONS:
        raise HTTPException(status_code=404, detail="Lesson not found")
    access = verify_session(session_id)
    if not access["paid"]:
        raise HTTPException(status_code=403, detail="A completed course purchase is required")
    return PAID_LESSONS[lesson_id]


import whatsapp_webhook as wa_webhook

app.add_api_route("/whatsapp/webhook", wa_webhook.verify, methods=["GET"])
app.add_api_route("/whatsapp/webhook", wa_webhook.receive, methods=["POST"])
