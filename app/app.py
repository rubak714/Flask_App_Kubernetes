from flask import Flask

app = Flask(__name__)


@app.get("/")
def home():
    return "Hello from Flask + Jenkins Pipeline!"


@app.get("/healthz")
def health():
    return {"status": "ok"}


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
