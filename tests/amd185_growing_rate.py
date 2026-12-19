"""Bounded RX5500/WSL growing-recording in-place rate test (STOCK-020).

Requires an already MCP-owned recording and the isolated .185 Docker lab.
Never starts/stops a recording, changes a tuner, or restarts the server.
"""
import argparse
import base64
import importlib.util
import json
import re
import time
import tomllib
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import ProxyHandler, Request, build_opener

from playwright.sync_api import sync_playwright
from windows_encoder_evidence import WindowsEncoderEvidence

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT.parent.parent / "workspace/opensagetv-vibe-android-client/persistent/config/firetv.toml"
WEB = ROOT.parent.parent / "workspace/opensagetv-vibe-WebClient-Plugin"
CONTAINER = "stock-amd185-lab"
PLUGIN = "sagetvffmpegpluginlinux"
spec = importlib.util.spec_from_file_location('commission', ROOT / 'scripts/commission-mobile.py')
C = importlib.util.module_from_spec(spec)
spec.loader.exec_module(C)


def request(base, auth, path, values):
    headers = {"Authorization": auth}
    body = urlencode(values).encode()
    with build_opener(ProxyHandler({})).open(Request(base + path, data=body, headers=headers), timeout=20) as response:
        return json.load(response)


def remote(remote_host, command):
    # The exact container is read-only to this observer. Mutations use MCP.
    if not hasattr(remote_host, '_powershell'):
        return C.remote(remote_host, 'docker exec sagetvopen-sagetv-server-java11-gpu ' + command)
    encoded = "@{output=(& wsl.exe -d SageTV-Intel185 -u root -- docker exec " + CONTAINER + " " + command + "|Out-String)}|ConvertTo-Json -Compress"
    return remote_host._powershell(encoded)["output"].strip()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--job", required=True)
    parser.add_argument("--media", type=int, required=True)
    parser.add_argument("--airing", type=int, required=True)
    parser.add_argument("--server", choices=('windows_intel_wsl', 'vibe'), default='windows_intel_wsl')
    parser.add_argument("--engine", choices=('chromium', 'webkit'), default='chromium')
    args = parser.parse_args()
    assert re.fullmatch(r"[0-9a-f]{32}", args.job)
    cfg = tomllib.loads(CONFIG.read_text(encoding="utf-8"))["servers"]
    server = cfg[args.server]
    assert server["address"] == ('192.168.10.185' if args.server == 'windows_intel_wsl' else '192.168.10.232')
    web_user = server.get("web_username") or cfg["vibe"]["web_username"]
    web_password = server.get("web_password") or cfg["vibe"]["web_password"]
    web_base = server["web_base_url"].rstrip("/")
    mcp_base = server["core_mcp_base_url"].rstrip("/")
    mcp_auth = "Bearer " + server["core_mcp_token"]
    web_auth = "Basic " + base64.b64encode((web_user + ":" + web_password).encode()).decode()
    mcp = lambda action, **kw: request(mcp_base, mcp_auth, "/v1/control", {"action": action, **kw})
    web = lambda path, **kw: request(web_base, web_auth, path, kw)
    job = mcp("recording.test", operation="status", job_id=args.job)
    assert job["recording"] and job["mediaFileId"] == args.media and job["airingId"] == args.airing
    deadline = time.monotonic() + 30
    while True:
        activity = mcp("server.activity")
        assert activity["recordingCount"] == 1
        if activity["uiContextCount"] == 0 and activity["connectedClientCount"] == 0: break
        assert time.monotonic() < deadline, "Existing UI/client is not idle"
        time.sleep(.5)
    other = {'safeToRestart': True}
    if args.server == 'windows_intel_wsl':
        assert cfg["vibe"]["address"] == "192.168.10.232"
        other = request(cfg["vibe"]["core_mcp_base_url"].rstrip("/"), "Bearer " + cfg["vibe"]["core_mcp_token"], "/v1/control", {"action": "server.activity"})
        assert other["safeToRestart"] and other["recordingCount"] == 0
    original = mcp("plugin.config_get", plugin_id=PLUGIN, setting="stdinctrl.runtime_bitrate_control")["value"]
    assert original in ("true", "false")
    report = {"job": job, "engine": args.engine, "otherServerIdle": other["safeToRestart"], "originalOptIn": original, "changes": []}
    changed = False
    session = None
    try:
        if original == "false":
            mcp("plugin.config_set", plugin_id=PLUGIN, setting="stdinctrl.runtime_bitrate_control", expected="false", value="true", confirm="true")
            changed = True
        with sync_playwright() as pw:
            browser = (pw.chromium.launch(headless=True, executable_path="C:/Program Files/Google/Chrome/Application/chrome.exe")
                       if args.engine == 'chromium' else pw.webkit.launch(headless=True))
            context = browser.new_context(viewport={"width": 1280, "height": 900}, http_credentials={"username": web_user, "password": web_password}, service_workers="block")
            page = context.new_page()
            browser_events=[]
            page.on('console',lambda msg: browser_events.append('console '+msg.type+': '+msg.text[:300]))
            page.on('pageerror',lambda err: browser_events.append('pageerror '+str(err)[:300]))
            def on_response(response):
                nonlocal session
                if response.request.method == "POST" and "api/miniclient" in response.url and "action=start" in response.url:
                    try:
                        body = response.json()
                        if body.get("session"): session = body["session"]
                    except Exception: pass
            page.on("response", on_response)
            page.route("**/js/miniclient.js?*", lambda route: route.fulfill(response=(response := route.fetch(headers={**route.request.headers, "Authorization": web_auth})), body=response.body().decode().replace("})();", "window.__vibeTestSnapshot=()=>playback.snapshot();window.__vibeTestDebug=()=>({runtime:timeline.state?.runtimeBitrateControl,qualityBusy,qualityLastResult,bufferReportBusy,qualityRecommendation:qualityAdvisor.recommendation,timelinePending:timeline.model().pending});})();", 1)))
            settings = {"player": "hls", "videoMode": "transcode", "encoder": "vaapi" if args.server == 'windows_intel_wsl' else "qsv", "videoKbps": 4000, "resolution": "480", "allowFallback": False, "runtimeBitrateControl": True}
            prefs = {"mute": True, "maxBufferSeconds": 30, "adaptiveQuality": True, "adaptiveMinimumKbps": 2000}
            page.add_init_script("localStorage.setItem('sagetvWebMiniClientId','DA92A86446BF');localStorage.setItem('sagetvWebStreaming.v1',JSON.stringify(" + json.dumps(settings) + "));localStorage.setItem('sagetvWebMiniClientSettings.v1',JSON.stringify(" + json.dumps(prefs) + "));" )
            try:
                page.goto(web_base + "/SageTVWebPlayer/miniclient.html?_vibeReload=stock020", wait_until="domcontentloaded")
                page.wait_for_function("connectionStatus.textContent.toLowerCase().startsWith('connected')", timeout=45000)
                identity = "da92a86446bf"
                deadline = time.monotonic() + 30
                while identity not in mcp("ui.list").get("contexts", []):
                    assert time.monotonic() < deadline
                    page.wait_for_timeout(300)
                mcp("media.watch", context=identity, media_id=args.media, wait_ms=0)
                try:
                    page.wait_for_function("videoPlane.videoWidth>0&&videoPlane.currentTime>1&&!videoPlane.paused", timeout=30000)
                except Exception:
                    current=page.evaluate("window.__vibeTestSnapshot?.()")
                    hls_status=None
                    if current and re.fullmatch(r'[0-9a-f]{32}',current.get('id','')):
                        target=web_base+'/SageTVWebPlayer/api/hls?'+urlencode({'action':'status','session':current['id']})
                        try:
                            with build_opener(ProxyHandler({})).open(Request(target,headers={'Authorization':web_auth}),timeout=10) as response:
                                hls_status=json.load(response)
                        except Exception as error:hls_status={'fetchError':str(error)}
                    report['startupFailure']={
                        'connection':page.evaluate("document.getElementById('connectionStatus')?.textContent"),
                        'video':page.evaluate("({width:videoPlane.videoWidth,time:videoPlane.currentTime,paused:videoPlane.paused,error:videoPlane.error?.message})"),
                        'snapshot':current,
                        'hlsStatus':hls_status,
                        'body':page.locator('body').inner_text()[-1600:],
                        'events':browser_events[-20:],
                        'ui':mcp('ui.state',context=identity)}
                    raise
                state = page.evaluate("__vibeTestSnapshot()")
                window = mcp("ui.state", context=identity)
                available_ms = int(window["seekEndMs"]) - int(window["seekStartMs"])
                assert available_ms > 45000, "Growing recording lacks a safe buffered seek window"
                mcp("media.seek", context=identity, target_ms="15000", absolute="false")
                page.wait_for_function("videoPlane.videoWidth>0&&videoPlane.currentTime>1&&!videoPlane.paused", timeout=60000)
                page.wait_for_timeout(2000)
                state = page.evaluate("__vibeTestSnapshot()")
                token = state["id"]
                assert re.fullmatch(r"[0-9a-f]{32}", token) and state["delivery"] == "hls"
                report["producer"] = token
                report["availableMsBeforeSeek"] = available_ms
                report["startup"] = {"videoWidth": page.evaluate("videoPlane.videoWidth"), "encoder": state["status"].get("encoder"), "hardwareDecode": state["status"].get("hardwareDecode"), "hardwareFilters": state["status"].get("hardwareFilters")}
                report["startupStatus"] = state["status"]
                with (WindowsEncoderEvidence(ROOT, "0" * 32, server="windows_fixed") if args.server == 'windows_intel_wsl' else C.ssh(C.configuration('vibe'))) as host:
                    def encoder():
                        process = remote(host, "ps -eo pid,comm,args")
                        candidates = [int(line.split(None, 2)[0]) for line in process.splitlines() if len(line.split(None, 2)) == 3 and line.split(None, 2)[1] == "ffmpeg.real" and "/" + token + "/progress.log" in line]
                        if not candidates:
                            report['processSnapshot'] = [line for line in process.splitlines() if 'ffmpeg' in line.lower() or token in line][-25:]
                        assert len(candidates) == 1, candidates
                        pid = candidates[0]
                        stat = remote(host, "cat /proc/" + str(pid) + "/stat")
                        return {"pid": pid, "startTicks": stat.rsplit(")", 1)[1].split()[19]}
                    owner = encoder()
                    report["encoderIdentity"] = owner
                    def controllers():
                        return json.loads(mcp("plugin.adaptive_test", plugin_id=PLUGIN, operation="status")["sessions"])
                    deadline = time.monotonic() + 30
                    observations = []
                    while True:
                        current_controllers = controllers()
                        observations.append(current_controllers)
                        available = [c for c in current_controllers if c.get("eligible") and c.get("inPlace") and c.get("reportAgeMs", 99999) < 10000]
                        if len(available) == 1: break
                        if time.monotonic() >= deadline:
                            report["qualified"] = False
                            report["controllerObservations"] = observations[-4:]
                            raise AssertionError("No unique live in-place controller: " + json.dumps(observations[-1]))
                        page.wait_for_timeout(500)
                    selected = available[0]
                    initial = int(selected["observedKbps"])
                    low = int(selected['minimumKbps'])
                    high = min(int(selected['maximumKbps']), initial * 5 // 4)
                    assert low < high <= int(selected['maximumKbps'])
                    report["initialKbps"] = initial
                    report['controllerBefore'] = selected
                    try:
                        for index, target in enumerate((high, low, high)):
                            if index: page.wait_for_timeout(16000)
                            current = next(c for c in controllers() if c["sessionId"] == selected["sessionId"])
                            assert current["eligible"] and current["inPlace"]
                            before_files = sorted(remote(host, "find /tmp/sagetv-webplayer-hls/" + token + " -maxdepth 1 -name seg_*.ts -type f").splitlines())
                            accepted = mcp("plugin.adaptive_test", plugin_id=PLUGIN, operation="override", session_id=current["sessionId"], expected_revision=str(current["revision"]), target_kbps=str(target), lease_seconds="45", confirm="true")
                            before = page.evaluate("videoPlane.currentTime")
                            page.wait_for_timeout(17500)
                            after = page.evaluate("videoPlane.currentTime")
                            assert after > before + 3 and encoder() == owner
                            raw = remote(host, "find /tmp/sagetv-webplayer-hls/" + token + " -maxdepth 1 -name seg_*.ts -type f")
                            files = sorted(raw.splitlines())[-3:]
                            assert len(files) == 3
                            rates = []
                            for file in files:
                                probe = remote(host, "/opt/sagetv/server/plugins/SageTVFFmpegPlugin/runtime/ffprobe -v error -select_streams v:0 -show_entries packet=pts_time,duration_time,size -of json " + file)
                                packets = json.loads(probe)["packets"]
                                duration = max(float(p["pts_time"]) + float(p.get("duration_time", 0)) for p in packets) - min(float(p["pts_time"]) for p in packets)
                                rates.append(sum(int(p["size"]) for p in packets) * 8 / 1000 / duration)
                            measured = sum(rates) / len(rates)
                            report["changes"].append({"targetKbps": target, "accepted": accepted,
                                "controllerAfter": next(c for c in controllers() if c['sessionId'] == selected['sessionId']),
                                "clientRate": page.evaluate("window.__vibeTestSnapshot?.()?.status?.runtimeBitrateControl"),
                                "clientDebug": page.evaluate("window.__vibeTestDebug?.()"),
                                "browserEvents": browser_events[-20:],
                                "hlsStatus": page.evaluate("window.__vibeTestSnapshot?.()?.status"),
                                "segmentFilesBefore": before_files[-3:],
                                "segmentFilesAfter": files,
                                "encoderIdentityAfter": encoder(),
                                "measuredVideoKbps": round(measured, 2), "sameEncoder": True,
                                "consumerAdvancedSeconds": round(after - before, 2)})
                            assert files[-1:] != before_files[-1:], 'No new segment after rate request'
                            assert target * .6 < measured < target * 1.4, (target, measured)
                    finally:
                        current = next((c for c in controllers() if c["sessionId"] == selected["sessionId"]), None)
                        if current: mcp("plugin.adaptive_test", plugin_id=PLUGIN, operation="clear", session_id=current["sessionId"], expected_revision=str(current["revision"]), confirm="true")
                    assert len(report["changes"]) == 3 and report["changes"][0]["measuredVideoKbps"] > report["changes"][1]["measuredVideoKbps"] * 1.1 and report["changes"][2]["measuredVideoKbps"] > report["changes"][1]["measuredVideoKbps"] * 1.1
                report["recordingStillGrowing"] = mcp("recording.test", operation="status", job_id=args.job)["recording"]
                assert report["recordingStillGrowing"]
                report["qualified"] = True
            finally:
                page.close()
                if session:
                    try: web("/SageTVWebPlayer/api/miniclient", action="stop", session=session)
                    except Exception: pass
                context.close()
                browser.close()
    finally:
        if changed:
            mcp("plugin.config_set", plugin_id=PLUGIN, setting="stdinctrl.runtime_bitrate_control", expected="true", value="false", confirm="true")
        report["restoredOptIn"] = mcp("plugin.config_get", plugin_id=PLUGIN, setting="stdinctrl.runtime_bitrate_control")["value"]
        output = ROOT.parent.parent / ("workspace/opensagetv-vibe-WebClient-Plugin/output/results/STOCK-020" if args.server == 'windows_intel_wsl' else "workspace/opensagetv-vibe-WebClient-Plugin/output/results/WEB-177")
        output.mkdir(parents=True, exist_ok=True)
        suffix = '_WEBKIT' if args.engine == 'webkit' else ''
        (output / (("AMD185_GROWING_RATE" if args.server == 'windows_intel_wsl' else "STOCK232_GROWING_RATE") + suffix + ".json")).write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
