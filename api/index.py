# Vercel serverless entry point — wraps the Flask app
from app import app

# Vercel expects a WSGI-callable named `app` in this file


@app.route("/healthz")
def healthz():
    return "ok", 200
