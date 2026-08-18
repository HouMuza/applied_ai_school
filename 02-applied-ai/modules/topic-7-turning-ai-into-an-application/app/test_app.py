"""
Validates main.py's API end to end using FastAPI's TestClient -- no
server process, no network, but genuine HTTP request/response handling
(status codes, headers, JSON bodies), the same testing pattern from
Topic 1.

Run: python test_app.py
"""
from fastapi.testclient import TestClient

from main import API_KEY, app

with TestClient(app) as client:  # `with` runs the lifespan startup/shutdown
    print("Testing /health...")
    r = client.get("/health")
    assert r.status_code == 200 and r.json()["engine_loaded"] is True, r.json()
    print("  OK:", r.json())

    print("\nTesting /ask without auth (expect 401)...")
    r = client.post("/ask", json={"question": "How many sick days do I get?"})
    assert r.status_code == 401, r.json()
    print("  OK:", r.status_code, r.json())

    print("\nTesting /ask with correct auth...")
    r = client.post(
        "/ask", json={"question": "How many sick days do I get?"}, headers={"Authorization": f"Bearer {API_KEY}"}
    )
    assert r.status_code == 200, r.json()
    body = r.json()
    print("  OK:", body["answer"])
    print("  sources:", body["sources"])
    assert "10" in body["answer"], f"expected the sick-day count in the answer, got: {body['answer']!r}"

    print("\nTesting /ask with empty question (expect 400)...")
    r = client.post("/ask", json={"question": "   "}, headers={"Authorization": f"Bearer {API_KEY}"})
    assert r.status_code == 400, r.json()
    print("  OK:", r.status_code, r.json())

    print("\nAll tests passed.")
