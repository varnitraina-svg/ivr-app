"""
Test script for Vercel-deployed endpoints.
Usage: python test_vercel.py https://your-project.vercel.app
"""
import sys
import json
from urllib.request import Request, urlopen

if len(sys.argv) < 2:
    print("Usage: python test_vercel.py https://your-project.vercel.app")
    sys.exit(1)

BASE = sys.argv[1].rstrip("/")

print("=" * 60)
print(f"Testing: {BASE}")
print("=" * 60)

# Test 1: Health
print("\n[1] GET /api/health")
resp = json.loads(urlopen(f"{BASE}/api/health").read())
print(f"    Response: {resp}")
print(f"    {'PASS' if resp.get('status') == 'ok' else 'FAIL'}")

# Test 2: Webhook
print("\n[2] POST /api/webhook-test")
payload = json.dumps({"event": "test", "from": "+1234567890"}).encode()
req = Request(f"{BASE}/api/webhook-test", data=payload,
              headers={"Content-Type": "application/json"})
resp = json.loads(urlopen(req).read())
print(f"    Response: {resp}")
print(f"    {'PASS' if resp.get('received') == True else 'FAIL'}")
