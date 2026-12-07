"""Tiny zero-dependency HTTP web demo for indic-text-utils."""

from http.server import BaseHTTPRequestHandler, HTTPServer
import json

from .normalize import normalize_indic_text
from .numbers import format_indian_number, number_to_indian_words
from .transliterate import from_roman, to_roman

HTML_DEMO = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>indic-text-utils Demo</title>
<style>
  body { font-family: system-ui, sans-serif; max-width: 720px; margin: 2rem auto; padding: 0 1rem; background: #f8fafc; }
  .card { background: #fff; border: 1px solid #e2e8f0; border-radius: 12px; padding: 1rem; margin-bottom: 1rem; }
  input, select { width: 100%; padding: 0.55rem; margin: 0.4rem 0; box-sizing: border-box; }
  button { background: #15803d; color: #fff; border: 0; border-radius: 8px; padding: 0.6rem 1rem; cursor: pointer; font-weight: 600; }
  pre { background: #f1f5f9; padding: 0.8rem; border-radius: 8px; white-space: pre-wrap; }
</style>
</head>
<body>
  <h1>indic-text-utils Playground</h1>
  <div class="card">
    <select id="op">
      <option value="to_roman">Indic -> Roman</option>
      <option value="from_roman_kn">Roman -> Kannada</option>
      <option value="from_roman_hi">Roman -> Hindi</option>
      <option value="num_words">Number -> Indian Words</option>
      <option value="normalize">Normalize Text</option>
    </select>
    <input id="inp" placeholder="Enter Kannada/Hindi text, Roman text, or a number (e.g. 125000)" value="ನಮಸ್ಕಾರ ಬೆಳಗಾವಿ" />
    <button onclick="run()">Transform</button>
    <pre id="out"></pre>
  </div>
<script>
async function run() {
  const res = await fetch("/api/transform", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ op: document.getElementById("op").value, text: document.getElementById("inp").value })
  });
  const data = await res.json();
  document.getElementById("out").textContent = data.result || data.error;
}
</script>
</body>
</html>
"""


def run_transform(op: str, text: str) -> str:
    if op == "to_roman":
        return to_roman(text)
    if op == "from_roman_kn":
        return from_roman(text, "kn")
    if op == "from_roman_hi":
        return from_roman(text, "hi")
    if op == "num_words":
        n = int(text.replace(",", "").strip())
        return f"{format_indian_number(n)} -> {number_to_indian_words(n, 'en')}"
    if op == "normalize":
        return normalize_indic_text(text)
    raise ValueError(f"Unknown operation: {op}")


class _Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        body = HTML_DEMO.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        length = int(self.headers.get("Content-Length", "0"))
        raw = self.rfile.read(length)
        try:
            data = json.loads(raw.decode("utf-8"))
            result = run_transform(str(data.get("op", "")), str(data.get("text", "")))
            payload = json.dumps({"result": result}).encode("utf-8")
            self.send_response(200)
        except Exception as exc:
            payload = json.dumps({"error": str(exc)}).encode("utf-8")
            self.send_response(400)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.end_headers()
        self.wfile.write(payload)

    def log_message(self, format, *args):
        return


def run_demo_server(port: int = 8080) -> None:
    server = HTTPServer(("127.0.0.1", port), _Handler)
    print(f"indic-text demo running at http://127.0.0.1:{port}")
    server.serve_forever()
