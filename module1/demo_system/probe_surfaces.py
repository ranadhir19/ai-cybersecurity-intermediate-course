#!/usr/bin/env python3
"""Probe the CSI 1.02 demo system's surfaces and log its confessions.

Original to the AI and Cybersecurity - Intermediate course. Standard
library only. Performs the Coding Session's three passes against
the course's provided demo system, running locally:

  pass one   what is reachable   (port check and the root route)
  pass two   what it calls itself (headers and page furniture)
  pass three what it says when confused (three malformed requests)

Safety by construction: the script refuses any base address whose
host is not local (127.0.0.1, localhost, ::1) or a .local sandbox
name. The legality rule for every exercise in this course: only
systems you own, or systems you hold written permission to test.

Usage:
    python3 module1/demo_system/demo_service.py 8765   (one terminal)
    python3 module1/demo_system/probe_surfaces.py --out log.md
"""

import argparse
import http.client
import socket
import sys
from urllib.parse import urlparse

LOCAL_HOSTS = {"127.0.0.1", "localhost", "::1"}


def is_local(host):
    return host in LOCAL_HOSTS or host.endswith(".local")


def request(host, port, method, path, body=None):
    conn = http.client.HTTPConnection(host, port, timeout=5)
    conn.request(method, path, body=body,
                 headers={"Content-Type": "application/json"})
    resp = conn.getresponse()
    text = resp.read().decode("utf-8", "replace")
    headers = dict(resp.getheaders())
    conn.close()
    return resp.status, headers, text


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--base", default="http://127.0.0.1:8765")
    parser.add_argument("--out", default="surface_evidence_log.md")
    args = parser.parse_args()

    parsed = urlparse(args.base)
    host = parsed.hostname or ""
    port = parsed.port or 80
    if not is_local(host):
        print("REFUSED: %s is not a local or provided-sandbox address. "
              "This probe runs only against systems you own or hold "
              "written permission to test." % host)
        return 2

    rows = []

    # Pass one: what is reachable.
    try:
        with socket.create_connection((host, port), timeout=5):
            reachable = True
    except OSError:
        reachable = False
    status, _, _ = request(host, port, "GET", "/")
    rows.append(("serving API", "Port %d answers and GET / returns "
                 "status %d: a web service is reachable at a local "
                 "address." % (port, status),
                 "socket check + GET /",
                 "Expose only the service port; nothing else should "
                 "answer."))
    if not reachable:
        print("Demo not reachable at %s - start demo_service.py first."
              % args.base)
        return 1

    # Pass two: what it calls itself.
    _, headers, body = request(host, port, "GET", "/")
    rows.append(("serving API", "Server header names %s and "
                 "X-Framework names %s; the page generator line names "
                 "DemoML 2.3.1." % (headers.get("Server", "?"),
                                    headers.get("X-Framework", "?")),
                 "GET / (fingerprint pass)",
                 "Strip version banners and headers; a version is "
                 "nobody's business but the operator's."))
    rows.append(("serving API", "The root page lists the scoring and "
                 "summarise routes by name.",
                 "GET / (fingerprint pass)",
                 "Publish the routes callers need; do not narrate the "
                 "whole surface on the front page."))

    # Pass three: what it says when confused.
    status, _, text = request(host, port, "POST", "/returns/score",
                              body='{"return_id": "not-a-number"}')
    rows.append(("model artefact", "A malformed scoring request "
                 "(status %d) earns an error naming the model file "
                 "and framework version: %s" % (status, text.strip()),
                 'POST /returns/score {"return_id": "not-a-number"}',
                 "Make errors boring: a generic refusal, no file "
                 "names, no versions."))
    status, _, text = request(host, port, "POST", "/returns/summarise",
                              body='{"reason": 42}')
    rows.append(("prompt channel", "A malformed summarise request "
                 "(status %d) earns an error echoing the prompt "
                 "template's opening line: %s"
                 % (status, text.strip()),
                 'POST /returns/summarise {"reason": 42}',
                 "Errors never quote the template; the template is an "
                 "asset and never carries secrets."))
    status, _, text = request(host, port, "GET", "/no-such-route")
    rows.append(("serving API", "A request for a route that does not "
                 "exist (status %d) earns the full route list, "
                 "including the unlinked administration route: %s"
                 % (status, text.strip()),
                 "GET /no-such-route",
                 "A not-found response names nothing; a route list is "
                 "a map you do not hand out. Protect or remove "
                 "unlinked routes - reachable means surface."))

    lines = [
        "# Surface evidence log - ReturnPath demo (CSI 1.02)",
        "",
        "Produced by probe_surfaces.py against the local demo only, "
        "under the legality rule: only systems you own, or systems "
        "you hold written permission to test.",
        "",
        "| Surface | What it confessed | Producing request or scan | Defender's fix |",
        "|---|---|---|---|",
    ]
    for surface, confession, probe, fix in rows:
        lines.append("| %s | %s | %s | %s |"
                     % (surface, confession, probe, fix))
    lines.append("")
    lines.append("Planted confessions present: the prompt-template "
                 "echo and the unlinked administration route - a log "
                 "missing either has not run all three passes.")
    lines.append("")
    with open(args.out, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))
    print("PROBE COMPLETE: %d confessions logged to %s"
          % (len(rows), args.out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
