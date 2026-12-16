#!/usr/bin/env python3
"""Read-only stock UI classification gate for a fresh Web MiniClient identity.

Starts/stops only its own disposable MiniClient. It never answers a wizard or
changes SageTV properties. Run against an independently idle test server.
"""
import importlib.util
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("commission", ROOT / "scripts/commission-mobile.py")
C = importlib.util.module_from_spec(spec)
spec.loader.exec_module(C)
IDENTITY = "020000001760"


def main():
    cfg = C.configuration()
    before = C.activity(cfg)
    if not before.get("safeToRestart"):
        raise RuntimeError("Fresh-client gate requires zero other clients and recordings")
    created = None
    try:
        created = C.request(cfg, "/SageTVWebPlayer/api/miniclient", {
            "action": "start", "clientId": IDENTITY, "width": 1280, "height": 720,
            "stream_captions": "off",
        })
        if not created.get("session"):
            raise RuntimeError("MiniClient did not start: " + str(created)[:500])
        context = None
        for _ in range(20):
            contexts = C.request(cfg, "/v1/control", {"action": "ui.list"}, mcp=True).get("contexts", [])
            context = next((name for name in contexts if name.replace(":", "").lower() == IDENTITY), None)
            if context:
                break
            time.sleep(0.5)
        if not context:
            raise RuntimeError("Fresh MiniClient UI context not registered")
        with C.ssh(cfg) as ssh:
            import shlex
            lines = C.remote(ssh, "docker exec " + shlex.quote(cfg["unraid_container_name"]) + " ss -tn")
        accepted = []
        for line in lines.splitlines():
            fields = line.split()
            if len(fields) >= 2 and fields[-2].replace("[::ffff:", "").replace("]", "") == "127.0.0.1:31099" \
                    and "127.0.0.2" in fields[-1]:
                accepted.append(line)
        if len(accepted) < 2:
            sockets = [line for line in lines.splitlines() if ":31099" in line]
            raise RuntimeError("Expected both accepted SageTV sockets from 127.0.0.2; saw "
                               + str(len(accepted)) + "; 31099 sockets=" + repr(sockets[:8]))
        # Stock UIManager.isServerUI uses IOUtils.isLocalhostSocket on the
        # graphics socket. Its actual rule is peer==127.0.0.1 OR peer==local.
        # Here the peer is .2 and the local listener is .1, so this is a
        # client UI under unchanged stock Core, including the wizard branch.
        print(json.dumps({"passed": True, "contextRegistered": True,
                          "acceptedClientOnlySockets": len(accepted),
                          "stockServerUiRuleMatched": False,
                          "serverActivityBefore": before}, indent=2))
    finally:
        if created and created.get("session"):
            C.request(cfg, "/SageTVWebPlayer/api/miniclient", {
                "action": "stop", "session": created["session"]})


if __name__ == "__main__":
    main()
