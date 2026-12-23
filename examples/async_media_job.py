"""XiaoGP AI (小钢炮 AI) unified async media API example (Video / Image / Voice / Upscale).

Always query GET /api/groups first to obtain real dispatch_group_id values and live pricing.
Docs: https://xiaogp.cn/api-docs | Live catalog: https://xiaogp.cn/models
"""
import os
import time
import requests

BASE_URL = os.getenv("XIAOGP_ORIGIN", "https://xiaogp.cn").rstrip("/")
API_KEY = os.environ["XIAOGP_API_KEY"]
HEADERS = {"Authorization": f"Bearer {API_KEY}"}


def list_groups():
    resp = requests.get(f"{BASE_URL}/api/groups", headers=HEADERS, timeout=15)
    resp.raise_for_status()
    return resp.json()


def submit_job(dispatch_group_id: str, payload: dict) -> str:
    body = {"dispatch_group_id": dispatch_group_id, **payload}
    resp = requests.post(f"{BASE_URL}/api/jobs", headers=HEADERS, json=body, timeout=30)
    resp.raise_for_status()
    data = resp.json()
    return data.get("job_id") or data.get("id")


def poll_job(job_id: str, interval: float = 3.0, max_wait: float = 300.0) -> dict:
    deadline = time.time() + max_wait
    while time.time() < deadline:
        resp = requests.get(f"{BASE_URL}/api/jobs/{job_id}", headers=HEADERS, timeout=15)
        resp.raise_for_status()
        result = resp.json()
        status = result.get("status")
        if status in ("succeeded", "failed", "cancelled"):
            return result
        time.sleep(interval)
    raise TimeoutError(f"Job {job_id} did not finish within {max_wait}s")


if __name__ == "__main__":
    groups = list_groups()
    print(f"Fetched model groups from {BASE_URL}/api/groups:")
    print(groups if isinstance(groups, dict) else groups[:3])
