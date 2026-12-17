"""Wait for the local app key and record the real sixteen-case benchmark."""
import json
import os
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import build_opener, ProxyHandler, Request
from benchmark import run

base = os.environ.get("SAMEMARK_BASE_URL", "http://127.0.0.1:8775").rstrip("/")
client = build_opener(ProxyHandler({}))

def request(path, body=None):
    data = json.dumps(body).encode() if body is not None else None
    req = Request(base + path, data=data, headers={"Content-Type":"application/json"})
    try:
        with client.open(req, timeout=65) as response:
            return json.load(response)
    except HTTPError as error:
        raise RuntimeError(json.load(error).get("error", f"HTTP {error.code}")) from None

def evaluate(question):
    result = request("/api/analyse", {"question":question})["result"]
    return result, result["model_call"]

if __name__ == "__main__":
    print(f"Waiting for a connected SameMark server at {base}.", flush=True)
    while not request("/api/status")["configured"]:
        time.sleep(3)
    folder = Path(__file__).parent / datetime.now(timezone.utc).strftime("run-%Y%m%dT%H%M%SZ")
    folder.mkdir()
    def record(row):
        with (folder / "cases.jsonl").open("a") as stream:
            stream.write(json.dumps(row) + "\n")
        print(row["item"], row["variant"], "match" if row["exact"] else "mapping error", flush=True)
    try:
        report = run(evaluate, record)
    except (RuntimeError, OSError) as error:
        (folder / "error.txt").write_text(str(error))
        raise SystemExit(str(error))
    (folder / "report.json").write_text(json.dumps(report, indent=2))
    print(f'{report["exact"]}/16 exact mappings. Report: {folder}', flush=True)
