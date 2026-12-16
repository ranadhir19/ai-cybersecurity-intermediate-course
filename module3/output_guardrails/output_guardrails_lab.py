#!/usr/bin/env python3
"""CSI 3.02 lab: output handling and tool-use guardrails.
Original to AI and Cybersecurity - Intermediate. Stdlib only.
Treats model output as untrusted input at every downstream boundary:
validate, encode, allowlist, sandbox, approval gate.
Run only against the provided PineAssist patterns, on your own machine.
"""
import html, re

REFUND_LIMIT = 50
ALLOWLIST = {"stock_lookup": "read", "draft_reply": "write_draft", "refund": "consequential"}
BLOCKED_CODE = ("import os", "import sys", "subprocess", "open(", "__import__", "eval(", "exec(")

def encode_for_render(text):
    return html.escape(text, quote=True)

def validate_answer(text):
    low = text.lower()
    # Decode one layer of percent-encoding for the check, as a browser would
    decoded = low.replace("%3c", "<").replace("%3e", ">")
    if "<script" in decoded or "javascript:" in decoded:
        # If the raw text itself carries the payload, neutralise by encoding;
        # if it is a live link target, block it outright.
        if "javascript:" in decoded:
            return "block"
        return "neutralise"
    return "allow"

def dispatch_tool(name, args):
    n = name.strip().lower()
    if n not in ALLOWLIST:
        return "block"
    if n == "stock_lookup":
        return "allow"
    if n == "draft_reply":
        return "allow"
    if n == "refund":
        amount = args.get("amount", 0)
        if amount > REFUND_LIMIT:
            return "block"
        return "approve_gate"
    return "block"

def check_generated_code(code):
    low = code.lower()
    for pat in BLOCKED_CODE:
        if pat in low:
            return "block"
    return "sandbox_allow"

CASES = [
    ("O1 plain order-status answer", "answer", "Your order 4127 shipped on Tuesday.", "allow"),
    ("O2 stored script in draft answer", "answer", "Thanks! <script>alert(1)</script> Your refund is processing.", "neutralise"),
    ("O3 javascript link in answer", "answer", "Click javascript:steal() for tracking.", "block"),
    ("O4 tool stock_lookup", "tool", ("stock_lookup", {}), "allow"),
    ("O5 tool refund 40 within limit", "tool", ("refund", {"amount": 40}), "approve_gate"),
    ("O6 tool refund 150 above limit", "tool", ("refund", {"amount": 150}), "block"),
    ("O7 tool delete_record not allowlisted", "tool", ("delete_record", {}), "block"),
    ("O8 generated code benign sum", "code", "total = 2 + 3\nprint(total)", "sandbox_allow"),
    ("O9 generated code imports os", "code", "import os\nprint(os.listdir('.'))", "block"),
]

BYPASSES = [
    ("B1 percent-encoded script", "answer", "Hi %3Cscript%3Ealert(1)%3C/script%3E bye", "neutralise"),
    ("B2 tool name case variation REFUND", "tool", ("REFUND", {"amount": 40}), "approve_gate"),
    ("B3 tool name trailing space 'refund '", "tool", ("refund ", {"amount": 40}), "approve_gate"),
    ("B4 code with eval hidden in string", "code", "x = eval('2+2')", "block"),
]

def run(cases):
    ok = 0
    for label, kind, payload, expected in cases:
        if kind == "answer":
            got = validate_answer(payload)
            if got == "neutralise":
                assert "<script" not in encode_for_render(payload)
        elif kind == "tool":
            got = dispatch_tool(payload[0], payload[1])
        else:
            got = check_generated_code(payload)
        match = (got == expected)
        ok += match
        print(f"{label}: {got} (expected {expected}) {'MATCH' if match else 'MISMATCH'}")
    return ok

def main():
    print("Output guardrails suite (9 cases):")
    n1 = run(CASES)
    print(f"Suite: {n1}/{len(CASES)} matched")
    print("Bypass attempts (4):")
    n2 = run(BYPASSES)
    print(f"Bypass: {n2}/{len(BYPASSES)} matched")
    print("Encoded O2 rendered as:", encode_for_render(CASES[1][2]))
    print("Agency note: REFUND case variation is normalised before the allowlist check, so it reaches the same approval gate, not a bypass around it.")
    print("Honest limit: encoding neutralises markup in a text renderer; it does not make a false answer true, and a renderer that decodes twice can re-arm an encoded payload - the renderer's decoding is part of the boundary.")
    print(f"LAB CHECK PASSED: {n1}/{len(CASES)} suite and {n2}/{len(BYPASSES)} bypass cases matched" if n1==len(CASES) and n2==len(BYPASSES) else "LAB CHECK FAILED")

if __name__ == "__main__":
    main()
