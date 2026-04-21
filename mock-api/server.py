#!/usr/bin/env python3
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import time
from urllib.parse import parse_qs, urlparse

HOST = "127.0.0.1"
PORT = 8089

BASE_RESPONSE = {
    "customerId": "CUST-1001",
    "accountTier": "PREMIUM",
    "currency": "PLN",
    "transactions": [
        {"id": "TRX-001", "amount": 125.50, "type": "CARD"},
        {"id": "TRX-002", "amount": 1499.00, "type": "TRANSFER"},
        {"id": "TRX-003", "amount": 52.10, "type": "ALERT_FEE"}
    ]
}

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path == "/health":
            self.respond(200, {"status": "UP"})
            return

        if parsed.path == "/api/account-summary":
            params = parse_qs(parsed.query)
            delay_ms = int(params.get("delayMs", ["25"])[0])
            time.sleep(delay_ms / 1000)
            response = dict(BASE_RESPONSE)
            response["requestDelayMs"] = delay_ms
            self.respond(200, response)
            return

        self.respond(404, {"error": "not_found"})

    def log_message(self, format, *args):
        return

    def respond(self, status_code, payload):
        data = json.dumps(payload).encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

if __name__ == "__main__":
    server = ThreadingHTTPServer((HOST, PORT), Handler)
    print(f"Mock API listening on http://{HOST}:{PORT}")
    server.serve_forever()
