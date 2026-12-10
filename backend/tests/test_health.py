from __future__ import annotations


def test_health_returns_ok(client):
    response = client.get("/health")
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ok"
    assert body["service"] == "SupportIQ"


def test_openapi_docs_available(client):
    assert client.get("/openapi.json").status_code == 200
