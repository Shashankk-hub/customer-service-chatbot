import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from chatbot import get_response


PAGE = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Customer Support Chatbot</title>
  <style>
    :root { --blue: #2563eb; --light: #f8fafc; --border: #dbe2ea; }
    * { box-sizing: border-box; }
    body { margin: 0; font-family: system-ui, sans-serif; background: var(--light); }
    .chat { max-width: 680px; height: 100vh; margin: auto; display: flex; flex-direction: column; background: white; }
    header { padding: 18px 20px; color: white; background: var(--blue); }
    header h1 { margin: 0; font-size: 20px; }
    #messages { flex: 1; overflow-y: auto; padding: 20px; }
    .message { max-width: 78%; margin: 8px 0; padding: 11px 14px; border-radius: 16px; line-height: 1.4; }
    .bot { background: #eef2ff; border-bottom-left-radius: 4px; }
    .user { margin-left: auto; color: white; background: var(--blue); border-bottom-right-radius: 4px; }
    form { display: flex; gap: 8px; padding: 12px; border-top: 1px solid var(--border); }
    input { flex: 1; padding: 12px; border: 1px solid var(--border); border-radius: 10px; font-size: 16px; }
    button { border: 0; border-radius: 10px; padding: 12px 18px; color: white; background: var(--blue); font-weight: 700; cursor: pointer; }
  </style>
</head>
<body>
  <main class="chat">
    <header><h1>Customer Support</h1></header>
    <div id="messages" aria-live="polite">
      <div class="message bot">Hello! I can help with orders, refunds, payments, or support hours.</div>
    </div>
    <form id="chat-form">
      <input id="message" name="message" placeholder="Ask a question..." autocomplete="off" required>
      <button type="submit">Send</button>
    </form>
  </main>
  <script>
    const form = document.getElementById("chat-form");
    const input = document.getElementById("message");
    const messages = document.getElementById("messages");
    function add(text, who) {
      const div = document.createElement("div");
      div.className = "message " + who;
      div.textContent = text;
      messages.appendChild(div);
      messages.scrollTop = messages.scrollHeight;
    }
    form.addEventListener("submit", async (event) => {
      event.preventDefault();
      const text = input.value.trim();
      if (!text) return;
      add(text, "user");
      input.value = "";
      const response = await fetch("/chat", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({message: text})
      });
      const data = await response.json();
      add(data.response, "bot");
    });
  </script>
</body>
</html>
"""


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/" or self.path == "/index.html":
            body = PAGE.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        else:
            self.send_error(404)

    def do_POST(self):
        if self.path != "/chat":
            self.send_error(404)
            return

        length = int(self.headers.get("Content-Length", 0))
        try:
            payload = json.loads(self.rfile.read(length))
            message = str(payload.get("message", ""))
        except (json.JSONDecodeError, AttributeError):
            message = ""

        body = json.dumps({"response": get_response(message)}).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args):
        print("%s - %s" % (self.address_string(), format % args))


if __name__ == "__main__":
    server = ThreadingHTTPServer(("127.0.0.1", 8000), Handler)
    print("Customer chatbot running at http://127.0.0.1:8000")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        server.server_close()
