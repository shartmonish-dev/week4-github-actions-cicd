import sys
import time
import urllib.error
import urllib.request

url = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8080"
last_error = None

for attempt in range(15):
    try:
        with urllib.request.urlopen(url, timeout=3) as response:
            body = response.read().decode("utf-8", errors="replace")
            if response.status != 200:
                raise RuntimeError(f"Unexpected HTTP status: {response.status}")
            if "Automated Deployment Pipeline" not in body:
                raise RuntimeError("Expected page heading was not found.")
            print(f"Smoke test passed: {url} returned HTTP 200 and expected content.")
            raise SystemExit(0)
    except (urllib.error.URLError, TimeoutError, RuntimeError) as exc:
        last_error = exc
        time.sleep(2)

print(f"Smoke test failed after retries: {last_error}", file=sys.stderr)
raise SystemExit(1)
