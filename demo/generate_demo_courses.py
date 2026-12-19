#!/usr/bin/env python3
"""Generate Samae AI demo courses through the live headless API.

Usage:
  python3 demo/generate_demo_courses.py --base URL --code ACCESS_CODE [--only id1,id2] [--workers 3]
Writes results to demo/results.json (merged by id) and prints progress.
"""
import argparse, json, os, sys, threading, time, urllib.request, urllib.error, uuid
from concurrent.futures import ThreadPoolExecutor, as_completed

HERE = os.path.dirname(os.path.abspath(__file__))

def http_json(url, method="GET", body=None, cookie=None, timeout=90):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method)
    req.add_header("Content-Type", "application/json")
    req.add_header("Accept", "application/json")
    if cookie:
        req.add_header("Cookie", cookie)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            raw = r.read().decode("utf-8", "replace")
            try:
                return r.status, json.loads(raw), r.headers
            except Exception:
                return r.status, raw, r.headers
    except urllib.error.HTTPError as e:
        raw = e.read().decode("utf-8", "replace")
        try:
            payload = json.loads(raw)
        except Exception:
            payload = raw
        return e.code, payload, e.headers

def login(base, code):
    status, payload, headers = http_json(f"{base}/api/access-code/verify", "POST", {"code": code})
    if status != 200:
        raise SystemExit(f"Access code login failed: {status} {payload}")
    cookies = []
    for k, v in headers.items():
        if k.lower() == "set-cookie":
            cookies.append(v.split(";", 1)[0])
    if not cookies:
        raise SystemExit("No access cookie returned by verify endpoint")
    return "; ".join(cookies)

def load_results():
    path = os.path.join(HERE, "results.json")
    if os.path.exists(path):
        return json.load(open(path))
    return {}

def save_results(res):
    with open(os.path.join(HERE, "results.json"), "w") as f:
        json.dump(res, f, ensure_ascii=False, indent=2)

def generate_one(base, cookie, course, res, lock):
    cid = course["id"]
    req = course["requirement"]
    status, payload, _ = http_json(f"{base}/api/generate-classroom", "POST", {"requirement": req}, cookie)
    if status != 202:
        return cid, {"status": "error", "error": f"start {status}: {payload}"}
    job_id = payload.get("jobId")
    with lock:
        res[cid] = {"label": course["label"], "language": course["language"], "jobId": job_id, "status": "running", "base": base}
        save_results(res)
    if not job_id:
        return cid, {"status": "error", "error": f"no jobId: {payload}"}
    t0 = time.time()
    last = ""
    retried = 0
    while True:
        time.sleep(7)
        st, p, _ = http_json(f"{base}/api/generate-classroom/{job_id}", "GET", None, cookie)
        if st == 404:
            return cid, {"status": "error", "error": "job disappeared (404)"}
        if st != 200:
            continue
        line = f"{p.get('status')} {p.get('step')} {p.get('progress')}% {p.get('scenesGenerated','?')}/{p.get('totalScenes','?')} {p.get('message','')}"
        if line != last:
            print(f"[{cid}] {int(time.time()-t0)}s {line}", flush=True)
            last = line
        if p.get("status") == "succeeded":
            r = p.get("result", {})
            out = {"status": "succeeded", "classroomId": r.get("classroomId"), "url": r.get("url"),
                   "scenesCount": r.get("scenesCount"), "warning": r.get("warning"), "elapsed": int(time.time()-t0)}
            with lock:
                res[cid].update(out); save_results(res)
            return cid, out
        if p.get("status") == "failed" or p.get("done"):
            if p.get("retryable") and retried < 2:
                retried += 1
                print(f"[{cid}] paused ({p.get('error')}); retrying step {retried}/2", flush=True)
                rc, rp, _ = http_json(f"{base}/api/generation-runs/{job_id}/retry", "POST",
                                      {"commandId": f"samae-retry-{uuid.uuid4()}"}, cookie)
                if rc == 200:
                    continue
                print(f"[{cid}] retry refused {rc} {rp}", flush=True)
            out = {"status": "failed", "error": p.get("error") or p.get("message"), "elapsed": int(time.time()-t0)}
            with lock:
                res[cid].update(out); save_results(res)
            return cid, out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", required=True)
    ap.add_argument("--code", required=True)
    ap.add_argument("--only", default="")
    ap.add_argument("--workers", type=int, default=3)
    ap.add_argument("--timeout", type=int, default=1200)
    args = ap.parse_args()
    base = args.base.rstrip("/")
    courses = json.load(open(os.path.join(HERE, "course-prompts.json")))
    if args.only:
        wanted = {x.strip() for x in args.only.split(",") if x.strip()}
        courses = [c for c in courses if c["id"] in wanted]
    cookie = login(base, args.code)
    print("Access cookie acquired", flush=True)
    res = load_results()
    lock = threading.Lock()
    with ThreadPoolExecutor(max_workers=max(1, args.workers)) as ex:
        futs = [ex.submit(generate_one, base, cookie, c, res, lock) for c in courses]
        for f in as_completed(futs, timeout=args.timeout):
            cid, out = f.result()
            print(f"DONE [{cid}] -> {out.get('status')} {out.get('url','')} {out.get('error','')}", flush=True)
    final = load_results()
    print(json.dumps({k: {kk: vv for kk, vv in v.items() if kk in ('status','url','classroomId','scenesCount','error','warning','elapsed')} for k, v in final.items()}, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
