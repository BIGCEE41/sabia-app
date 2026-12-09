# Código de Bolso | Pocket Code

Beginner Python and SQL learning app in Brazilian Portuguese and English. The 14 lessons include two free introductions and a full one-time course. The Vercel frontend is a lightweight static web app; its Python API, SQL practice endpoint, Stripe Checkout, and WhatsApp webhook run together on Railway.

## Local development

Python lesson snippets use a restricted interpreter for variables, printing, basic math, comparisons, conditionals, for loops, lists, and simple functions. It blocks imports, file access, and network access. The SQL lab starts each query with a fresh in-memory sample database containing students and enrollments.

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r streamlit-requirements.txt
```

Run the API from the project root:

```powershell
uvicorn payment_api:app --host 127.0.0.1 --port 8001
```

In another terminal, serve the Vercel frontend locally:

```powershell
cd frontend
python -m http.server 5500
```

Open `http://localhost:5500`. The frontend uses the local API by default when served from localhost. The Streamlit version remains available for local prototyping with `streamlit run app.py`.

## Deploy the frontend to Vercel

The code is prepared for deployment, but it is not public yet: this workspace is not connected to a GitHub repository or Vercel/Railway account. Push the project to a GitHub repository first. Then deploy the project root to Railway and generate its public domain. Railway recognizes `main.py` and installs the API dependencies from the root `requirements.txt`.

Next, import the same repository into Vercel and set its project **Root Directory** to `frontend`. It is a static HTML, CSS, and JavaScript app; no build command or Node dependencies are required. Set the Railway API URL in `frontend/config.js` before deploying:

```js
window.CBP_CONFIG = { apiBaseUrl: "https://your-api.up.railway.app" };
```

Redeploy the Vercel project after changing the API URL. Copy the resulting Vercel URL into Railway's `APP_URL` and `CORS_ORIGINS` variables, then redeploy the Railway service. This allows the checkout return URL and browser API requests to use the live site.

## Deploy the API to Railway

Deploy the project root (the directory containing `main.py`, `payment_api.py`, `course_content.py`, `python_sandbox.py`, and `requirements.txt`). Railway's Python builder detects `main.py` and starts FastAPI. Its API-only `requirements.txt` avoids installing Streamlit on Railway. Generate a Railway public domain, then set these service variables:

- `STRIPE_SECRET_KEY`
- `APP_URL` — the Vercel website URL, without a trailing slash
- `CORS_ORIGINS` — the Vercel website URL; add a local origin only for development
- `STRIPE_ENABLE_PIX=true` only if Pix is enabled for the Stripe account
- `WHATSAPP_TOKEN`, `WHATSAPP_PHONE_NUMBER_ID`, `WHATSAPP_VERIFY_TOKEN`, `META_APP_SECRET`
- `GRAPH_API_VERSION=v27.0` (the current default can be changed when Meta releases new versions)

The API charges **R$ 89,90 BRL once** using Stripe Checkout `mode="payment"`; the amount is fixed in `payment_api.py`. It verifies purchases server-side and serves paid lesson bodies only after a valid paid Checkout Session is supplied. If using Pix, enable it in Stripe and use an eligible Brazilian Stripe account; Pix is one-time and BRL only. Keep live secrets in Railway variables and never commit them.

The WhatsApp webhook callback URL is `https://your-api.up.railway.app/whatsapp/webhook`. Configure GET verification and subscribe to message events in Meta. Real messaging requires a Meta WhatsApp Business account, approved credentials, and a public HTTPS callback.

## Before public sales

- Add learner accounts and durable entitlements. For this MVP, the successful Checkout Session ID is a bearer access token stored in that browser; a learner who loses it cannot recover access on another device.
- Add webhook-based purchase fulfillment and refund handling.
- Add a privacy notice and an explicit, revocable WhatsApp opt-in before sending any learning messages.
- Confirm the price, tax handling, payment account eligibility, and course materials before promotion.
- Run the Brazilian learner pilot in [brazil_launch_plan.md](brazil_launch_plan.md).
