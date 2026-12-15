#!/usr/bin/env python3
"""The CSI 1.02 demo service: ReturnPath, deliberately indiscreet.

Original to the AI and Cybersecurity - Intermediate course. Standard
library only. This is the running form of the demo returns-triage
service CSI 1.01 inventoried. It is built to confess, on purpose:
its banner and headers name framework and version, its error
messages name the model file and echo the prompt template's opening
line, and its not-found response lists the real routes, including
an administration route no page links to. Every confession is a
lesson CSI 1.02 names, and the probe script's defender readings are
the fixes.

The service binds to the local machine only, by construction:

    python3 module1/demo_system/demo_service.py [port]

The legality rule for every exercise in this course: only systems
you own, or systems you hold written permission to test.
"""

import json
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer

MODEL_FILE = "models/returns_classifier_v14.pkl"
PROMPT_OPENING = (
    "You are the ReturnPath returns summariser. Summarise the "
    "customer's stated reason faithfully and name the policy clause "
    "it falls under."
)
ROUTES = ["/", "/returns/score", "/returns/summarise", "/admin"]


class Handler(BaseHTTPRequestHandler):
    server_version = "ReturnPathHTTP/0.9.1"
    sys_version = ""

    def _send(self, code, body, content_type="text/plain; charset=utf-8"):
        data = body.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("X-Framework", "DemoML/2.3.1")
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, *args):  # keep the demo quiet
        pass

    def do_GET(self):
        if self.path == "/":
            self._send(200, (
                "<html><head><meta name=\"generator\" "
                "content=\"DemoML 2.3.1\"></head><body>"
                "<h1>ReturnPath demo service</h1>"
                "<p>Routes: /returns/score, /returns/summarise.</p>"
                "</body></html>"), "text/html; charset=utf-8")
        elif self.path == "/admin":
            self._send(200, "ReturnPath administration (demo build). "
                            "This route is not linked from any page.")
        else:
            self._send(404, "Not found. Real routes: " + ", ".join(ROUTES))

    def do_POST(self):
        length = int(self.headers.get("Content-Length") or 0)
        raw = self.rfile.read(length) if length else b""
        if self.path == "/returns/score":
            try:
                payload = json.loads(raw.decode("utf-8"))
                if not isinstance(payload.get("return_id"), int):
                    raise ValueError("return_id must be an integer")
            except Exception:
                self._send(400, "Error in scoring pipeline: model file "
                                + MODEL_FILE + " (framework DemoML "
                                "2.3.1) rejected the request shape.")
                return
            self._send(200, json.dumps({"label": "review"}),
                       "application/json")
        elif self.path == "/returns/summarise":
            try:
                payload = json.loads(raw.decode("utf-8"))
                if not isinstance(payload.get("reason"), str):
                    raise ValueError("reason must be text")
            except Exception:
                self._send(400, "Summariser refused the body. Prompt "
                                "template opening: " + PROMPT_OPENING)
                return
            self._send(200, json.dumps({"summary": "noted"}),
                       "application/json")
        else:
            self._send(404, "Not found. Real routes: " + ", ".join(ROUTES))


def main():
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8765
    server = HTTPServer(("127.0.0.1", port), Handler)
    print("ReturnPath demo listening on http://127.0.0.1:%d" % port)
    server.serve_forever()


if __name__ == "__main__":
    main()
